"""Compilateur de graphes cognitifs.

Le compilateur fait volontairement peu de choses:
1. charger un fichier de lois;
2. charger un graphe Python exposant ``build_graph()``;
3. calculer la signature de chaque operateur depuis ses aretes;
4. verifier que cette signature existe dans les lois du registre du noeud.

Les noms concrets des modules, comme ``XGB`` ou ``Enc_Transformer``, ne sont
jamais des lois. Seul compte le registre declare dans le graphe.

Usage:
    python3 Compilateur/compil-cog.py Compilateur/exemple-main.py --trace
    python3 Compilateur/compil-cog.py Compilateur/exemple-main.py --laws Compilateur/lois-transitions.yaml
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from pathlib import Path


DEFAULT_LAW_FILE = Path(__file__).with_name("lois-transitions.yaml")

# Les types sont les atomes du compilateur. Les alias permettent d'ecrire les
# lois dans une notation lisible sans obliger les graphes a utiliser les memes
# noms internes.
TYPE_ALIASES = {
    "O": "O",
    "phi": "phi",
    "eta": "eta",
    "eta_bar": "eta_bar",
    "alpha": "alpha",
    "beta": "beta",
    "gamma": "gamma",
    "m": "m",
    "S": "S",
    "s": "s",
    "vartheta": "vartheta",
    "f": "f",
    "xi": "xi",
    "eta'_A": "eta_other",
    "eta_A": "eta_other",
    "eta_other": "eta_other",
    "eta'_s": "eta_subj",
    "eta_s": "eta_subj",
    "eta_subj": "eta_subj",
    "eta'_{s,STM}": "eta_stm",
    "eta_STM": "eta_stm",
    "eta_stm": "eta_stm",
    "eta'_{s,LTM}": "eta_ltm",
    "eta_LTM": "eta_ltm",
    "eta_ltm": "eta_ltm",
    "Per": "Per",
    "Cog": "Cog",
    "Act": "Act",
    "Pi": "Pi",
    "R": "R",
    "M": "M",
    "H": "H",
    "C": "C",
}

TYPE_LABELS = {
    "eta_other": "eta'_A",
    "eta_subj": "eta'_s",
    "eta_stm": "eta'_{s,STM}",
    "eta_ltm": "eta'_{s,LTM}",
}

# Dans une loi, le suffixe + signifie "un ou plusieurs etats de ce type".
# Exemple: [alpha+, beta+] valide alpha, alpha, beta -> beta.
REPEATED_TYPE_SUFFIX = "+"

# Convention graphique: les cercles et fonctions sont des etats typables; les
# autres formes sont des operateurs compiles.
STATE_STYLES = {"circle", "function"}

# Les aretes de controle paramètrent un module. Elles ne comptent pas comme
# entree de l'operateur cible.
CONTROL_EDGE = "control"

# Compatibilite pratique avec les anciens graphes: une loi a sortie unique peut
# accepter plusieurs sorties du meme type, par exemple alpha -> alpha, alpha.
ALLOW_REPEATED_SINGLE_OUTPUT = True


@dataclass(frozen=True)
class Law:
    name: str
    register: str
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]


@dataclass(frozen=True)
class LawBook:
    laws: tuple[Law, ...]
    control_laws: frozenset[tuple[str, str]]
    forbidden: frozenset[tuple[str, str]]
    register_modules: dict[str, str]


@dataclass(frozen=True)
class CompileSuccess:
    node: str
    law: str
    signature: str


@dataclass(frozen=True)
class CompileFailure:
    node: str
    reason: str


def type_name(value: str | None) -> str:
    if value is None:
        return "?"
    if value.endswith(REPEATED_TYPE_SUFFIX):
        return f"{type_name(value[:-1])}{REPEATED_TYPE_SUFFIX}"
    return TYPE_LABELS.get(value, value)


def signature_text(inputs, outputs) -> str:
    left = ", ".join(type_name(item) for item in inputs) if inputs else "empty"
    right = ", ".join(type_name(item) for item in outputs) if outputs else "empty"
    return f"[{left}] -> [{right}]"


def parse_type(value: str) -> str:
    value = value.strip()
    suffix = ""
    if value.endswith(REPEATED_TYPE_SUFFIX):
        value = value[:-1].strip()
        suffix = REPEATED_TYPE_SUFFIX
    if value not in TYPE_ALIASES:
        raise ValueError(f"type inconnu: {value}")
    return f"{TYPE_ALIASES[value]}{suffix}"


def split_list(value: str) -> list[str]:
    """Split a YAML inline list while preserving commas inside {...}."""

    items = []
    start = 0
    depth = 0
    for index, char in enumerate(value):
        if char == "{":
            depth += 1
        elif char == "}":
            depth = max(0, depth - 1)
        elif char == "," and depth == 0:
            items.append(value[start:index].strip())
            start = index + 1
    items.append(value[start:].strip())
    return [item for item in items if item]


def parse_type_list(value: str) -> tuple[str, ...]:
    value = value.strip()
    if value == "[]":
        return ()
    if not (value.startswith("[") and value.endswith("]")):
        raise ValueError(f"liste de types attendue: {value}")
    inner = value[1:-1].strip()
    if not inner:
        return ()
    return tuple(parse_type(item) for item in split_list(inner))


def strip_comment(line: str) -> str:
    return line.split("#", 1)[0].rstrip()


def indentation(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def key_value(line: str) -> tuple[str, str]:
    if ":" not in line:
        raise ValueError(f"ligne invalide: {line}")
    key, value = line.split(":", 1)
    return key.strip(), value.strip()


def load_lawbook(path: Path | str = DEFAULT_LAW_FILE) -> LawBook:
    """Load the small YAML subset used by lois-transitions.yaml.

    Structure attendue:
      registres -> registre -> loi -> [{entrees, sorties}]
      modules   -> registre: module_controlable
      controle  -> [{source, cible}]
      interdits -> [{source, cible}]
    """

    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"fichier de lois introuvable: {path}")

    section = None
    register = None
    law_name = None
    current_inputs = None
    current_pair = None

    laws: list[Law] = []
    control_laws: set[tuple[str, str]] = set()
    forbidden: set[tuple[str, str]] = set()
    register_modules: dict[str, str] = {}

    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = strip_comment(raw).strip()
        if not line:
            continue

        indent = indentation(raw)
        try:
            if indent == 0:
                section, value = key_value(line)
                if value or section not in {"registres", "modules", "controle", "interdits"}:
                    raise ValueError(f"section inconnue ou invalide: {line}")
                register = law_name = current_inputs = current_pair = None
                continue

            if section == "registres":
                if indent == 2:
                    register, value = key_value(line)
                    if value:
                        raise ValueError(f"registre invalide: {line}")
                elif indent == 4:
                    law_name, value = key_value(line)
                    if value:
                        raise ValueError(f"loi invalide: {line}")
                elif indent == 6 and line.startswith("- "):
                    key, value = key_value(line[2:].strip())
                    if key != "entrees":
                        raise ValueError("cle 'entrees' attendue")
                    current_inputs = parse_type_list(value)
                elif indent == 8:
                    key, value = key_value(line)
                    if key != "sorties" or register is None or law_name is None:
                        raise ValueError("cle 'sorties' attendue apres une entree")
                    laws.append(Law(law_name, register, current_inputs or (), parse_type_list(value)))
                    current_inputs = None
                else:
                    raise ValueError(f"indentation inattendue: {line}")

            elif section == "modules":
                if indent != 2:
                    raise ValueError(f"module invalide: {line}")
                reg, module = key_value(line)
                register_modules[reg] = parse_type(module)

            elif section in {"controle", "interdits"}:
                if indent == 2 and line.startswith("- "):
                    key, value = key_value(line[2:].strip())
                    if key != "source":
                        raise ValueError("cle 'source' attendue")
                    current_pair = {"source": parse_type(value)}
                elif indent == 4:
                    key, value = key_value(line)
                    if key != "cible" or current_pair is None:
                        raise ValueError("cle 'cible' attendue apres source")
                    pair = (current_pair["source"], parse_type(value))
                    if section == "controle":
                        control_laws.add(pair)
                    else:
                        forbidden.add(pair)
                    current_pair = None
                else:
                    raise ValueError(f"transition invalide: {line}")

        except ValueError as exc:
            raise ValueError(f"{path}:{line_number}: {exc}") from exc

    return LawBook(tuple(laws), frozenset(control_laws), frozenset(forbidden), register_modules)


def load_graph(path: Path):
    """Load a Python graph file exposing build_graph()."""

    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"fichier introuvable: {path}")

    graph_dir = str(path.parent.resolve())
    if graph_dir not in sys.path:
        sys.path.insert(0, graph_dir)

    module_name = path.stem.replace("-", "_")
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"impossible de charger: {path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "build_graph"):
        raise AttributeError(f"{path} doit exposer build_graph().")

    graph = module.build_graph()
    if "nodes" not in graph or "edges" not in graph:
        raise ValueError("le graphe doit contenir 'nodes' et 'edges'.")
    return graph


def node_parts(node) -> dict:
    """Normalize tuple and dict node declarations."""

    if isinstance(node, dict):
        return {
            "label": node.get("label", ""),
            "style": node.get("block_style", "rectangle"),
            "register": node.get("register", ""),
            "type": node.get("type"),
        }

    label, style, register = node[:3]
    return {
        "label": label,
        "style": style,
        "register": register,
        "type": node[4] if len(node) > 4 else None,
    }


def is_state_node(node) -> bool:
    return node_parts(node)["style"] in STATE_STYLES


def node_register(nodes, name: str) -> str:
    return node_parts(nodes[name])["register"]


def explicit_type(nodes, name: str, graph_types: dict) -> str | None:
    if name in graph_types:
        return parse_type(graph_types[name])
    declared = node_parts(nodes[name])["type"]
    return parse_type(declared) if declared else None


def inferred_type(nodes, name: str, graph_types: dict) -> str | None:
    """Infer a type when the graph did not declare one.

    This is intentionally only a convenience layer. A precise graph should put
    ambiguous types in graph["node_types"].
    """

    typed = explicit_type(nodes, name, graph_types)
    if typed:
        return typed

    parts = node_parts(nodes[name])
    label = str(parts["label"]).strip("$")
    register = parts["register"]

    if parts["style"] == "function" or label.startswith(("f_", r"f_")) or r"\tau" in label:
        return "f"
    if r"\vartheta" in label:
        return "vartheta"
    if r"\eta" in label:
        if "_A" in label:
            return "eta_other"
        if "STM" in label:
            return "eta_stm"
        if "LTM" in label:
            return "eta_ltm"
        if "_S" in label or "_s" in label or "^{G}" in label:
            return "eta_subj"
        return "eta"
    if r"\alpha" in label:
        return "alpha"
    if r"\beta" in label:
        return "beta"
    if r"\gamma" in label:
        return "gamma"
    if label.startswith("m") or r"\mathcal{C}" in label:
        return "m"
    if register in {"STM", "LTM", "memory"}:
        return "M"
    return None


def module_for_node(nodes, name: str, lawbook: LawBook, graph_modules: dict) -> str | None:
    """Return the controllable module associated with a node register."""

    if name in graph_modules:
        return parse_type(graph_modules[name])
    return lawbook.register_modules.get(node_register(nodes, name))


def edge_types(nodes, names: list[str], graph_types: dict) -> tuple[str | None, ...]:
    return tuple(inferred_type(nodes, name, graph_types) for name in names)


def same_multiset(left, right) -> bool:
    return Counter(left) == Counter(right)


def inputs_match(actual, expected) -> bool:
    """Match exact inputs plus optional repeated law atoms.

    A repeated atom is written ``alpha+`` in the law file. It consumes one or
    more actual ``alpha`` inputs. The match remains closed: any actual type not
    mentioned by the law still fails.
    """

    if not any(item.endswith(REPEATED_TYPE_SUFFIX) for item in expected):
        return same_multiset(actual, expected)

    remaining = Counter(actual)
    repeated_bases = []

    for item in expected:
        if item.endswith(REPEATED_TYPE_SUFFIX):
            repeated_bases.append(item[:-1])
            continue
        if remaining[item] < 1:
            return False
        remaining[item] -= 1

    for base in repeated_bases:
        if remaining[base] < 1:
            return False
        remaining[base] = 0

    return not any(remaining.values())


def outputs_match(actual, expected) -> bool:
    if same_multiset(actual, expected):
        return True
    return (
        ALLOW_REPEATED_SINGLE_OUTPUT
        and len(expected) == 1
        and actual
        and all(item == expected[0] for item in actual)
    )


def law_matches(law: Law, inputs, outputs) -> bool:
    return inputs_match(inputs, law.inputs) and outputs_match(outputs, law.outputs)


def operator_inputs(edges, node_name: str) -> list[str]:
    return [
        source
        for source, target, kind, _label in edges
        if target == node_name and kind != CONTROL_EDGE
    ]


def operator_outputs(nodes, edges, node_name: str) -> list[str]:
    return [
        target
        for source, target, _kind, _label in edges
        if source == node_name and target in nodes and is_state_node(nodes[target])
    ]


def validate_control_edge(nodes, edge, lawbook: LawBook, graph_types: dict, graph_modules: dict):
    source, target, kind, _label = edge
    if kind != CONTROL_EDGE:
        return None

    # Operator -> state control edges are just typed outputs, for example
    # H_config -> vartheta. Only state -> operator control edges are checked
    # against the control section.
    if not is_state_node(nodes[source]) or is_state_node(nodes[target]):
        return None

    source_type = inferred_type(nodes, source, graph_types)
    target_module = module_for_node(nodes, target, lawbook, graph_modules)
    if (source_type, target_module) in lawbook.control_laws:
        return None

    reason = f"controle non declare: {type_name(source_type)} -> {type_name(target_module)}"
    return CompileFailure(target, reason)


def validate_forbidden_edge(nodes, edge, lawbook: LawBook, graph_types: dict):
    source, target, kind, _label = edge
    if kind == CONTROL_EDGE:
        return None
    if not is_state_node(nodes[source]) or not is_state_node(nodes[target]):
        return None

    pair = (
        inferred_type(nodes, source, graph_types),
        inferred_type(nodes, target, graph_types),
    )
    if pair in lawbook.forbidden:
        return CompileFailure(target, f"transition interdite: {type_name(pair[0])} -> {type_name(pair[1])}")
    return None


def compile_operator(nodes, edges, name: str, lawbook: LawBook, graph_types: dict):
    if is_state_node(nodes[name]):
        return None

    inputs = edge_types(nodes, operator_inputs(edges, name), graph_types)
    outputs = edge_types(nodes, operator_outputs(nodes, edges, name), graph_types)

    if any(item is None for item in inputs + outputs):
        return CompileFailure(name, f"type indetermine dans {signature_text(inputs, outputs)}")

    register = node_register(nodes, name)
    candidates = [law for law in lawbook.laws if law.register == register]
    if not candidates:
        return CompileFailure(name, f"aucune loi declaree pour le registre '{register}'")

    matches = [law for law in candidates if law_matches(law, inputs, outputs)]
    if matches:
        # Prefer a name hint only for clearer traces; validity still depends
        # solely on register + signature.
        lower_name = name.lower()
        selected = next(
            (law for law in matches if law.name == name or law.name.lower() in lower_name),
            matches[0],
        )
        return CompileSuccess(name, selected.name, signature_text(inputs, outputs))

    expected = ", ".join(f"{law.name}: {signature_text(law.inputs, law.outputs)}" for law in candidates)
    return CompileFailure(
        name,
        f"aucune loi du registre '{register}' ne valide {signature_text(inputs, outputs)}. "
        f"Lois candidates: {expected}",
    )


def topological_order(nodes, edges):
    """Return a stable order; cycles are tolerated and appended at the end."""

    adjacency = defaultdict(list)
    indegree = {name: 0 for name in nodes}
    for source, target, _kind, _label in edges:
        if source in nodes and target in nodes:
            adjacency[source].append(target)
            indegree[target] += 1

    queue = deque(name for name in nodes if indegree[name] == 0)
    ordered = []
    while queue:
        node = queue.popleft()
        ordered.append(node)
        for target in adjacency[node]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)

    ordered_set = set(ordered)
    ordered.extend(name for name in nodes if name not in ordered_set)
    return ordered


def compile_graph(graph, lawbook: LawBook | None = None, report_all=False, trace=False):
    lawbook = lawbook or load_lawbook()
    nodes = graph["nodes"]
    edges = graph["edges"]
    graph_types = graph.get("node_types", {})
    graph_modules = graph.get("module_types", {})

    successes = []
    failures = []

    for edge in edges:
        failure = (
            validate_forbidden_edge(nodes, edge, lawbook, graph_types)
            or validate_control_edge(nodes, edge, lawbook, graph_types, graph_modules)
        )
        if failure:
            failures.append(failure)
            if not report_all:
                return successes, failures

    for name in topological_order(nodes, edges):
        result = compile_operator(nodes, edges, name, lawbook, graph_types)
        if isinstance(result, CompileSuccess):
            successes.append(result)
            if trace:
                print(f"OK {result.node}: {result.law} {result.signature}")
        elif isinstance(result, CompileFailure):
            failures.append(result)
            if not report_all:
                return successes, failures

    return successes, failures


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Compile un graphe cognitif.")
    parser.add_argument("graph_file", help="fichier Python contenant build_graph().")
    parser.add_argument("--laws", default=str(DEFAULT_LAW_FILE), help="fichier YAML des lois.")
    parser.add_argument("--all", action="store_true", help="afficher toutes les erreurs.")
    parser.add_argument("--trace", action="store_true", help="afficher les noeuds valides.")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv or sys.argv[1:])
    graph_path = Path(args.graph_file)
    if graph_path.suffix == "":
        graph_path = graph_path.with_suffix(".py")

    try:
        lawbook = load_lawbook(args.laws)
        graph = load_graph(graph_path)
        successes, failures = compile_graph(graph, lawbook, args.all, args.trace)
    except Exception as exc:  # noqa: BLE001 - CLI should print clean compiler errors.
        print(f"Compilation failed au chargement pour la raison \"{exc}\".")
        return 2

    if failures:
        first = failures[0]
        print(f"Compilation failed au noeud \"{first.node}\" pour la raison \"{first.reason}\".")
        if args.all and len(failures) > 1:
            print("\nAutres erreurs:")
            for failure in failures[1:]:
                print(f"- {failure.node}: {failure.reason}")
        return 1

    print(f"Compilation reussie. {len(successes)} noeud(s) operateur compiles.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
