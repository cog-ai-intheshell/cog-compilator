"""Consolidated cognitive-analysis library for compiled graphs."""

from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import sys

import graph_library

# ============================================================
# CANONICAL REGISTERS
# ============================================================

REGISTER_SOURCE = "system/mecanique_cognitive_appliquee.tex"
HOMEOSTASIS_REGISTER = "homeostasie"
CRITIQUE_REGISTER = "critique"
CONTROL_EDGE_KIND = "control"
CRITIQUE_EDGE_KIND = "critic"
SUPERVISION_EDGE_KIND = "supervision"
OPERATOR_NODE_STYLES = {"rectangle", "factor"}

SYSTEM_REFERENCE = {
    "name": r"\mathfrak{S}_{VSN-Tr-XGB}",
    "items": [
        r"\eta_j",
        "X",
        r"\alpha_X",
        r"\alpha_X^{\mathrm{sel}}",
        r"\beta_{Tr}",
        r"\eta'_s",
        r"\tilde{\alpha}_X^{\mathrm{sel}}",
        r"\beta_{XGB_{\Pi}}",
        r"\gamma_{\hat{y}}",
        "m",
        r"z_{H_R}",
        r"s_{H_R}",
        r"H_{\vartheta}",
    ],
}

REGISTER_ORDER = [
    "phenomenal",
    "perception",
    "memory",
    "STM",
    "LTM",
    "cognition",
    "action",
    "automatisme",
    "reflexe",
    "state",
    "homeostasie",
    "critique",
]

REGISTER_DEFINITIONS = {
    "phenomenal": {
        "title": "Sources phénoménales",
        "symbol": r"\eta",
        "status": "hors registre spécialisé",
        "definition": (
            "Le texte de référence place les phénomènes dans le système considéré "
            "avant l'énoncé des registres spécialisés. Ils sont les sources ou "
            "productions phénoménales auxquelles les registres appliquent leurs "
            "opérations."
        ),
        "rows": [
            (r"\eta_j", "phénomène d'entrée du système considéré"),
            (r"\eta'_s", "phénomène propre produit par la reconstruction"),
        ],
    },
    "perception": {
        "title": "Registre perception",
        "symbol": r"\mathcal{P}_{er}",
        "status": "registre canonique",
        "definition": (
            r"\mathcal{P}_{er} = "
            r"(0,\ \alpha_X,\ Rem_{\mathrm{Per}},\ \alpha_{\mathrm{clusters}},"
            r"\ \alpha_{\mathrm{sim}},\ 0)"
        ),
        "rows": [
            ("0", ""),
            (r"\alpha_X", "perception humaine agrégée en un dataset X"),
            (r"Rem_{\mathrm{Per}}", r"remémoration perceptive : \eta'_{S_{\mathrm{STM}}} \to \alpha_{Y,X_2}"),
            (
                r"Rem_{\mathrm{Per}}",
                (
                    r"remémoration perceptive : "
                    r"\eta_{S_{\mathrm{STM}}}^{\prime\mathrm{Reg}} \to \alpha_{\mathrm{clusters}}"
                ),
            ),
            (
                r"Rem_{\mathrm{Per}}",
                r"remémoration perceptive : \eta'_{S_{\mathrm{LTM}}} \to \alpha_{\mathrm{sim}}",
            ),
            (r"\alpha_{\mathrm{sim}}", "perception simulée issue de la mémoire long terme"),
            ("0", ""),
        ],
    },
    "cognition": {
        "title": "Registre cognition",
        "symbol": r"\mathcal{C}_{og}",
        "status": "registre canonique",
        "definition": (
            r"\mathcal{C}_{og} = (\mathrm{VSN}, "
            r"\mathrm{Enc}_{Tr}, \mathrm{Cross\ Attention}_{\mathrm{Cog}}, "
            r"\beta_{\mathrm{sim}}, \mathrm{Dec}_{Tr})"
        ),
        "rows": [
            (r"\mathrm{VSN}", "Variable Selection Network"),
            (r"\mathrm{Enc}_{Tr}", "encodeur du Transformer"),
            (
                r"\mathrm{Cross\ Attention}_{\mathrm{Cog}}",
                (
                    r"attention croisée cognitive : Q=\beta_{\mathrm{Enc}}, "
                    r"K,V=\beta_{\mathrm{memory}} \to \beta_{\mathrm{sim}}"
                ),
            ),
            (r"\beta_{\mathrm{sim}}", "état cognitif simulé"),
            (r"\mathrm{Dec}_{Tr}", "décodeur du Transformer"),
        ],
    },
    "STM": {
        "title": "Registre STM",
        "symbol": r"\mathrm{STM}",
        "status": "registre du graphe",
        "definition": (
            "Registre de mémoire court terme : il agrège les actions internes de "
            "l'Autre ou les paquets d'encodages de régime, puis produit un "
            "phénomène sujet."
        ),
        "rows": [
            (
                r"\Gamma_{A}\,\mathrm{aggr}_{\mathrm{STM}}",
                r"agrégation court terme : \Gamma_{A} \to \eta'_{S_{\mathrm{STM}}}",
            ),
            (
                r"B_{\mathrm{Reg}}\,\mathrm{aggr}_{\mathrm{STM}}",
                (
                    r"agrégation court terme : "
                    r"\{\beta_{\mathrm{Reg}}^{\Pi}(i)\}_{i=1}^{n} "
                    r"\to \eta_{S_{\mathrm{STM}}}^{\prime\mathrm{Reg}}"
                ),
            ),
        ],
    },
    "LTM": {
        "title": "Registre LTM",
        "symbol": r"\mathrm{LTM}",
        "status": "registre du graphe",
        "definition": (
            "Registre de mémoire long terme : il conserve les régimes encodés "
            "qui alimentent Clustering Pi ; les régimes appris par clustering "
            "sont ensuite conservés dans une mémoire dédiée et relus par "
            "Similarity R."
        ),
        "rows": [
            (
                r"\eta'_{\mathrm{Reg}}\,\mathrm{aggr}_{\mathrm{LTM}}",
                r"agrégation long terme : \eta'_{\mathrm{Reg}} \to \eta'_{S_{\mathrm{LTM}}}",
            ),
            (
                r"\eta'_{\mathrm{cluster}}\,\mathrm{aggr}_{\mathrm{learned}}",
                r"agrégation learned : \eta'_{\mathrm{cluster}} \to \eta'_{\mathrm{Reg,learned}}",
            ),
        ],
    },
    "memory": {
        "title": "Registre mémoire",
        "symbol": r"M",
        "status": "registre du compilateur",
        "definition": (
            "Registre de mémoire générique : il conserve des contenus "
            "phénoménaux intégrés ou des actions gamma, puis les rend "
            "relisibles par les registres perceptifs."
        ),
        "rows": [
            (r"overwrite", r"écriture mémoire : M \times \bar{\eta} \to M"),
            (r"append", r"ajout mémoire : M \times \bar{\eta} \to M"),
            (r"append", r"ajout de gamma : M \times \gamma \to M"),
            (r"read", r"lecture mémoire : M \to \bar{\eta}"),
        ],
    },
    "action": {
        "title": "Registre action",
        "symbol": r"\mathcal{A}_{ct}",
        "status": "registre canonique",
        "definition": (
            r"\mathcal{A}_{ct} = (0,\ "
            r"f_{\tau},\ \mathcal{A}_{ct,\tau},\ 0)"
        ),
        "rows": [
            ("0", ""),
            (r"f_{\tau}", r"fonction de seuil fournie à \mathcal{A}_{ct,\tau}"),
            (r"\mathcal{A}_{ct,\tau}", r"projection selon f_{\tau} : \beta^{\Pi}_{XGB} \times f_{\tau} \to \gamma_{\hat y}"),
            ("0", ""),
        ],
    },
    "automatisme": {
        "title": "Registre automatisme",
        "symbol": r"\Pi",
        "status": "registre canonique",
        "definition": (
            r"\Pi = (0,\ "
            r"\mathrm{XGB}_{\Pi},\ "
            r"\mathrm{Regime\ Encoder}_{\Pi},\ "
            r"\mathrm{Clustering}_{\Pi},\ 0)"
        ),
        "rows": [
            ("0", ""),
            (
                r"\mathrm{XGB}_{\Pi}",
                (
                    r"automatisme prédictif XGB : "
                    r"(\alpha_X^{ctx},\beta_{FM},\beta_{MFM},\beta_{CPD},\beta_{VSN},"
                    r"\beta_{Enc},\beta_{sim},\gamma_{cluster}) "
                    r"\to \beta_{proba}"
                ),
            ),
            (
                r"\mathrm{Regime\ Encoder}_{\Pi}",
                r"automatisme encodeur de régime : \beta_{\mathrm{Enc}} \to \beta_{\mathrm{Reg}}^{\Pi}",
            ),
            (r"\beta_{\mathrm{Reg}}^{\Pi}", "état beta encodé par le régime"),
            (
                r"\mathrm{Clustering}_{\Pi}",
                (
                    r"apprentissage des régimes appris : "
                    r"\alpha_{\mathrm{LTM}} \to \beta_{\mathrm{cluster}}"
                ),
            ),
            ("0", ""),
        ],
    },
    "reflexe": {
        "title": "Registre réflexes",
        "symbol": r"\mathcal{R}",
        "status": "registre canonique",
        "definition": r"\mathcal{R} = (\mathcal{B}_{R}, \phi_{R})",
        "rows": [
            (
                r"T_{Y_R}",
                (
                    "règle réflexe de cible : "
                    r"\alpha_{X2} \times f_{\eta'_A} \to \gamma_A"
                ),
            ),
            (
                r"\mathrm{Similarity}_{R}",
                (
                    r"assignation réflexe du régime courant : "
                    r"\alpha_{\mathrm{Reg,STM}} \times \alpha_{\mathrm{Reg,learned}} "
                    r"\to \gamma_{\mathrm{cluster}}"
                ),
            ),
            (
                r"\mathcal{B}_{R}",
                r"projection réflexe des métriques critiques : m \to z_{H_R}",
            ),
            (
                r"z_{H_R}",
                "représentation réflexe du paquet critique",
            ),
            (
                r"\phi_{R}",
                r"agrégation réflexe en score : z_{H_R} \to s_{H_R}",
            ),
            (
                r"s_{H_R}",
                "score réflexe final lu par l'homéostasie",
            ),
        ],
    },
    "state": {
        "title": "État interne",
        "symbol": r"S",
        "status": "support interne du graphe",
        "definition": (
            "Espace des états internes qui conditionnent les générations, les "
            "mises à jour et les configurations du système."
        ),
        "rows": [
            (r"S", "état interne disponible pour une génération"),
            (r"\Xi", r"mise à jour d'état : S \times \bar{\eta} \to S"),
        ],
    },
    "homeostasie": {
        "title": "Registre homéostasie",
        "symbol": r"H_\vartheta",
        "status": "registre canonique",
        "definition": (
            r"H_\vartheta = (\vartheta_{VSN}, "
            r"\vartheta_{\mathrm{Enc}_{Tr}}, "
            r"\vartheta_{\mathrm{Regime\ Encoder}}, "
            r"\vartheta_{\mathrm{Clustering}_{\Pi}}, "
            r"\vartheta_{\mathrm{Similarity}_{R}}, "
            r"\vartheta_{\mathrm{Cross\ Attention}}, "
            r"\vartheta_{\mathrm{Dec}_{Tr}}, "
            r"\vartheta_{\mathrm{XGB}_{\Pi}}, \vartheta_{\tau})"
        ),
        "rows": [
            (r"\vartheta_{VSN}", "activation ou non, nombre de couches"),
            (
                r"\vartheta_{\mathrm{Enc}_{Tr}}",
                "paramètres de l'encodeur, couches et têtes d'attention",
            ),
            (
                r"\vartheta_{\mathrm{Regime\ Encoder}}",
                "paramètres de l'automatisme Regime Encoder",
            ),
            (
                r"\vartheta_{\mathrm{Clustering}_{\Pi}}",
                "paramètres de l'automatisme Clustering Pi",
            ),
            (
                r"\vartheta_{\mathrm{Similarity}_{R}}",
                "paramètres de l'assignation par similarité",
            ),
            (
                r"\vartheta_{\mathrm{Cross\ Attention}}",
                "paramètres du module Cross Attention cognitif",
            ),
            (
                r"\vartheta_{\mathrm{Dec}_{Tr}}",
                "paramètres du décodeur, couches et têtes d'attention",
            ),
            (
                r"\vartheta_{\mathrm{XGB}_{\Pi}}",
                "paramètres de l'automatisme XGB",
            ),
            (r"\vartheta_{\tau}", "paramètre du seuil"),
        ],
        "aggregate": (
            r"\vartheta = "
            r"(\vartheta_{VSN}, \vartheta_{\mathrm{Enc}_{Tr}}, "
            r"\vartheta_{\mathrm{Regime\ Encoder}}, "
            r"\vartheta_{\mathrm{Clustering}_{\Pi}}, "
            r"\vartheta_{\mathrm{Similarity}_{R}}, "
            r"\vartheta_{\mathrm{Cross\ Attention}}, "
            r"\vartheta_{\mathrm{Dec}_{Tr}}, "
            r"\vartheta_{\mathrm{XGB}_{\Pi}}, \vartheta_{\tau})"
        ),
    },
    "critique": {
        "title": "Registre critique",
        "symbol": r"\mathcal{C}_{r}",
        "status": "registre canonique",
        "definition": (
            r"\mathcal{C}_{r} = ("
            r"\mathbf{M}_{\mathrm{classification}}, "
            r"\mathbf{M}_{\mathrm{decision}}, "
            r"\mathbf{M}_{\mathrm{generalization}}, "
            r"\mathbf{M}_{\mathrm{stability}}, "
            r"\mathbf{M}_{\mathrm{cooperation}}, "
            r"\mathbf{M}_{\mathrm{world-model}})"
        ),
        "rows": [
            (
                r"\mathbf{M}_{\mathrm{classification}}",
                "calcul des métriques de classification",
            ),
            (
                r"\mathbf{M}_{\mathrm{decision}}",
                "calcul des métriques de décision",
            ),
            (
                r"\mathbf{M}_{\mathrm{generalization}}",
                "calcul des métriques de généralisation",
            ),
            (
                r"\mathbf{M}_{\mathrm{stability}}",
                "calcul des métriques de stabilité",
            ),
            (
                r"\mathbf{M}_{\mathrm{cooperation}}",
                "calcul des métriques de contribution entre modules",
            ),
            (
                r"\mathbf{M}_{\mathrm{world-model}}",
                "calcul des métriques de représentation du monde",
            ),
        ],
        "aggregate": (
            r"m = (\mathbf{M}_{\mathrm{classification}}, "
            r"\mathbf{M}_{\mathrm{decision}}, "
            r"\mathbf{M}_{\mathrm{generalization}}, "
            r"\mathbf{M}_{\mathrm{stability}}, "
            r"\mathbf{M}_{\mathrm{cooperation}}, "
            r"\mathbf{M}_{\mathrm{world-model}})"
        ),
    },
}


# ============================================================
# GRAPH ANALYSIS
# ============================================================


def _node_register(node):
    parts = _node_parts(node)
    return parts["register"]


def _visible_register_order(show_homeostasie, show_critique):
    hidden_registers = set()
    if not show_homeostasie:
        hidden_registers.add(HOMEOSTASIS_REGISTER)
    if not show_critique:
        hidden_registers.add(CRITIQUE_REGISTER)
    return [register for register in REGISTER_ORDER if register not in hidden_registers]


def _resolve_show_homeostasie(show_homeostasie):
    if show_homeostasie is None:
        return graph_library.SHOW_HOMEOSTASIE
    return show_homeostasie


def _resolve_show_critique(show_critique):
    if show_critique is None:
        return graph_library.SHOW_CRITIQUE
    return show_critique


def _hidden_display_registers(show_homeostasie, show_critique):
    hidden_registers = set()
    if not show_homeostasie:
        hidden_registers.add(HOMEOSTASIS_REGISTER)
    if not show_critique:
        hidden_registers.add(CRITIQUE_REGISTER)
    return hidden_registers


def _hidden_display_edge_kinds(show_homeostasie, show_critique):
    hidden_edge_kinds = set()
    if not show_homeostasie:
        hidden_edge_kinds.add(CONTROL_EDGE_KIND)
    if not show_critique:
        hidden_edge_kinds.add(CRITIQUE_EDGE_KIND)
    return hidden_edge_kinds


def filter_graph_display(graph, show_homeostasie=None, show_critique=None):
    """Return a display-ready graph, optionally hiding display registers."""

    show_homeostasie = _resolve_show_homeostasie(show_homeostasie)
    show_critique = _resolve_show_critique(show_critique)
    hidden_registers = _hidden_display_registers(show_homeostasie, show_critique)
    hidden_edge_kinds = _hidden_display_edge_kinds(show_homeostasie, show_critique)

    if not hidden_registers and not hidden_edge_kinds:
        return graph

    if not isinstance(graph, dict):
        return graph

    if "nodes" not in graph:
        return {
            node_name: node
            for node_name, node in graph.items()
            if _node_register(node) not in hidden_registers
        }

    nodes = graph["nodes"]
    hidden_nodes = {
        node_name
        for node_name, node in nodes.items()
        if _node_register(node) in hidden_registers
    }
    visible_nodes = {
        node_name: node
        for node_name, node in nodes.items()
        if node_name not in hidden_nodes
    }

    visible_edges = [
        edge
        for edge in graph.get("edges", [])
        if edge[2] not in hidden_edge_kinds
        and edge[0] in visible_nodes
        and edge[1] in visible_nodes
    ]
    visible_edge_keys = {(source, target) for source, target, _kind, _label in visible_edges}

    filtered_graph = dict(graph)
    filtered_graph["nodes"] = visible_nodes
    filtered_graph["edges"] = visible_edges

    if "node_notes" in graph:
        filtered_graph["node_notes"] = {
            node_name: note
            for node_name, note in graph["node_notes"].items()
            if node_name in visible_nodes
        }

    if "positions" in graph:
        filtered_graph["positions"] = {
            node_name: position
            for node_name, position in graph["positions"].items()
            if node_name in visible_nodes
        }

    if "edge_draw_params" in graph:
        filtered_graph["edge_draw_params"] = {
            edge_key: params
            for edge_key, params in graph["edge_draw_params"].items()
            if edge_key in visible_edge_keys
        }

    if "node_types" in graph:
        filtered_graph["node_types"] = {
            node_name: node_type
            for node_name, node_type in graph["node_types"].items()
            if node_name in visible_nodes
        }

    if "module_types" in graph:
        filtered_graph["module_types"] = {
            node_name: module_type
            for node_name, module_type in graph["module_types"].items()
            if node_name in visible_nodes
        }

    return filtered_graph

def _graph_nodes(graph):
    if isinstance(graph, dict) and "nodes" in graph:
        return graph["nodes"]
    return graph


def _graph_notes(graph, node_notes):
    if node_notes is not None:
        return node_notes
    if isinstance(graph, dict):
        return graph.get("node_notes", {})
    return {}


def _node_parts(node):
    if isinstance(node, dict):
        return {
            "label": node.get("label", ""),
            "block_style": node.get("block_style", "rectangle"),
            "register": node.get("register", ""),
            "math_expression": node.get("math_expression", ""),
        }

    label, block_style, register = node[:3]
    math_expression = node[3] if len(node) > 3 else ""
    return {
        "label": label,
        "block_style": block_style,
        "register": register,
        "math_expression": math_expression,
    }


def _nodes_by_register(nodes):
    grouped = {}
    for node_name, node in nodes.items():
        parts = _node_parts(node)
        grouped.setdefault(parts["register"], []).append((node_name, parts))
    return grouped


def _print_line(output, text=""):
    output(text)


def _print_title(output, title):
    _print_line(output)
    _print_line(output, "=" * 78)
    _print_line(output, title)
    _print_line(output, "=" * 78)


def _print_subtitle(output, title):
    _print_line(output)
    _print_line(output, "-" * 78)
    _print_line(output, title)
    _print_line(output, "-" * 78)


def _print_reference_system(output, graph=None):
    if isinstance(graph, dict) and "nodes" in graph:
        nodes = _graph_nodes(graph)
        edges = _graph_edges(graph)
        registers = sorted({str(_node_parts(node)["register"]) for node in nodes.values()})
        _print_line(output, "Système généré depuis le graphe : \\mathfrak{S}_{\\mathcal{G}}")
        _print_line(
            output,
            (
                f"Cardinalités : |N_G|={len(nodes)}, |E_G|={len(edges)}, "
                f"{len(_operator_node_names(graph))} bloc(s) opératoire(s)."
            ),
        )
        _print_line(output, f"Registres visibles : {', '.join(registers)}")
        _print_line(output, f"Source canonique : {REGISTER_SOURCE}")
        return

    items = ", ".join(SYSTEM_REFERENCE["items"])
    _print_line(output, f"Système de référence : {SYSTEM_REFERENCE['name']}")
    _print_line(output, f"Composants : ({items})")
    _print_line(output, f"Source canonique : {REGISTER_SOURCE}")


def _print_canonical_definition(output, definition):
    _print_line(output, f"Statut : {definition['status']}")
    _print_line(output, f"Symbole : {definition['symbol']}")
    _print_line(output, f"Définition : {definition['definition']}")
    _print_line(output)
    _print_line(output, "Décomposition canonique :")

    for symbol, description in definition["rows"]:
        if description:
            _print_line(output, f"  - {symbol} : {description}")
        else:
            _print_line(output, f"  - {symbol}")

    aggregate = definition.get("aggregate")
    if aggregate:
        _print_line(output, f"Notation agrégée : {aggregate}")


def _print_graph_nodes(output, register_nodes, node_notes):
    if not register_nodes:
        _print_line(output)
        _print_line(output, "Instanciation dans le graphe : aucun noeud.")
        return

    _print_line(output)
    _print_line(output, f"Instanciation dans le graphe : {len(register_nodes)} noeud(s).")

    for node_name, parts in register_nodes:
        note = node_notes.get(node_name, "")
        note_suffix = f" | commentaire : {note}" if note else ""
        _print_line(
            output,
            (
                f"  - {node_name} | label : {parts['label']} | "
                f"style : {parts['block_style']} | "
                f"expression : {parts['math_expression']}{note_suffix}"
            ),
        )


def show_registres(
    graph,
    node_notes=None,
    output=print,
    show_homeostasie=None,
    show_critique=None,
):
    """Print graph nodes grouped by canonical cognitive register."""

    show_homeostasie = _resolve_show_homeostasie(show_homeostasie)
    show_critique = _resolve_show_critique(show_critique)
    graph = filter_graph_display(
        graph,
        show_homeostasie=show_homeostasie,
        show_critique=show_critique,
    )
    nodes = _graph_nodes(graph)
    notes = _graph_notes(graph, node_notes)
    grouped = _nodes_by_register(nodes)

    _print_title(output, "Étude des registres du graphe cognitif")
    _print_reference_system(output, graph)

    displayed_registers = set()
    for register in _visible_register_order(show_homeostasie, show_critique):
        definition = REGISTER_DEFINITIONS[register]
        register_nodes = grouped.get(register, [])

        _print_subtitle(output, definition["title"])
        _print_canonical_definition(output, definition)
        _print_graph_nodes(output, register_nodes, notes)

        displayed_registers.add(register)

    unknown_registers = sorted(set(grouped) - displayed_registers)
    if unknown_registers:
        _print_subtitle(output, "Registres non définis dans la nomenclature canonique")
        for register in unknown_registers:
            _print_line(output, f"Registre détecté : {register}")
            _print_graph_nodes(output, grouped[register], notes)

    _print_line(output)


def _latex_escape(value):
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in str(value))


def _latex_label(value):
    text = str(value)
    if text.startswith("$") and text.endswith("$"):
        return text
    return _latex_escape(text)


def _latex_symbol(value):
    text = str(value)
    if text == "0":
        return r"\(0\)"
    return rf"\({text}\)"


def _contains_latex_math(text):
    return "\\" in text or "_" in text or "^" in text


def _latex_inline_math(value):
    return rf"\({str(value).strip()}\)"


def _latex_rich_text(value):
    text = str(value)
    if not text:
        return ""

    if ":" in text:
        prefix, suffix = text.split(":", 1)
        if _contains_latex_math(suffix):
            return f"{_latex_escape(prefix)} : {_latex_inline_math(suffix)}"

    first_math_match = re.search(r"\\[A-Za-z]", text)
    if first_math_match and first_math_match.start() > 0:
        prefix = text[: first_math_match.start()]
        math = text[first_math_match.start() :]
        return f"{_latex_escape(prefix)}{_latex_inline_math(math)}"

    return _latex_escape(text)


def _latex_definition(definition):
    text = definition["definition"]
    if _contains_latex_math(text):
        return rf"\({text}\)"
    return _latex_escape(text)


def _latex_reference_system(graph=None):
    if isinstance(graph, dict) and "nodes" in graph:
        nodes = _graph_nodes(graph)
        edges = _graph_edges(graph)
        registers = sorted({str(_node_parts(node)["register"]) for node in nodes.values()})
        operator_count = len(_operator_node_names(graph))
        register_text = ", ".join(registers) if registers else "aucun"
        return "\n".join(
            [
                r"\textbf{Système généré depuis le graphe :} \(\mathfrak{S}_{\mathcal{G}}\)",
                "",
                (
                    r"\textbf{Cardinalités :} "
                    rf"\(|\mathcal{{N}}_{{\mathcal{{G}}}}|={len(nodes)}\), "
                    rf"\(|\mathcal{{E}}_{{\mathcal{{G}}}}|={len(edges)}\), "
                    rf"{operator_count} bloc(s) opératoire(s)."
                ),
                "",
                rf"\textbf{{Registres visibles :}} {_latex_escape(register_text)}",
                "",
                rf"\textbf{{Source canonique :}} \texttt{{{_latex_escape(REGISTER_SOURCE)}}}",
            ]
        )

    items = ", ".join(SYSTEM_REFERENCE["items"])
    return "\n".join(
        [
            rf"\textbf{{Système de référence :}} \({SYSTEM_REFERENCE['name']}\)",
            "",
            rf"\textbf{{Composants :}} \({items}\)",
            "",
            rf"\textbf{{Source canonique :}} \texttt{{{_latex_escape(REGISTER_SOURCE)}}}",
        ]
    )


def _latex_cognitive_macros():
    return "\n".join(
        [
            r"\newcommand{\ExtX}{\mathrm{Ext}_{X}}",
            r"\newcommand{\PopX}{\mathcal{P}_{er,X}}",
            r"\newcommand{\VSN}{\mathrm{VSN}}",
            r"\newcommand{\EncTr}{\mathrm{Enc}_{Tr}}",
            r"\newcommand{\DecTr}{\mathrm{Dec}_{Tr}}",
            r"\newcommand{\XGBPi}{\mathrm{XGB}_{\Pi}}",
            r"\newcommand{\AopTau}{\mathcal{A}_{ct,\tau}}",
            r"\newcommand{\Critic}{\mathcal{C}_{r}}",
            r"\newcommand{\ScoreBase}{\mathcal{B}_{R}}",
            r"\newcommand{\ScoreOp}{\phi_{R}}",
            r"\newcommand{\OptunaH}{\mathrm{Optuna}_{H}}",
        ]
    )


def _latex_canonical_table(definition):
    lines = [
        r"\begin{longtable}{@{}p{0.27\linewidth}p{0.65\linewidth}@{}}",
        r"\toprule",
        r"\textbf{Symbole} & \textbf{Statut canonique} \\",
        r"\midrule",
    ]

    for symbol, description in definition["rows"]:
        description_text = _latex_rich_text(description) if description else ""
        lines.append(rf"{_latex_symbol(symbol)} & {description_text} \\")

    lines.extend([r"\bottomrule", r"\end{longtable}"])

    aggregate = definition.get("aggregate")
    if aggregate:
        lines.extend(["", rf"\textbf{{Notation agrégée :}} \({aggregate}\)"])

    return "\n".join(lines)


def _latex_graph_nodes_table(register_nodes, node_notes):
    if not register_nodes:
        return r"\textit{Instanciation dans le graphe : aucun noeud.}"

    lines = [
        rf"\textit{{Instanciation dans le graphe : {len(register_nodes)} noeud(s).}}",
        "",
        r"\begin{longtable}{@{}p{0.16\linewidth}p{0.18\linewidth}p{0.13\linewidth}p{0.19\linewidth}p{0.24\linewidth}@{}}",
        r"\toprule",
        r"\textbf{Noeud} & \textbf{Label} & \textbf{Style} & \textbf{Expression} & \textbf{Commentaire} \\",
        r"\midrule",
    ]

    for node_name, parts in register_nodes:
        note = node_notes.get(node_name, "")
        lines.append(
            " & ".join(
                [
                    _latex_escape(node_name),
                    _latex_label(parts["label"]),
                    _latex_escape(parts["block_style"]),
                    _latex_escape(parts["math_expression"]),
                    _latex_escape(note),
                ]
            )
            + r" \\"
        )

    lines.extend([r"\bottomrule", r"\end{longtable}"])
    return "\n".join(lines)


def _render_registres_latex(
    graph,
    node_notes=None,
    show_homeostasie=None,
    show_critique=None,
):
    show_homeostasie = _resolve_show_homeostasie(show_homeostasie)
    show_critique = _resolve_show_critique(show_critique)
    graph = filter_graph_display(
        graph,
        show_homeostasie=show_homeostasie,
        show_critique=show_critique,
    )
    nodes = _graph_nodes(graph)
    notes = _graph_notes(graph, node_notes)
    grouped = _nodes_by_register(nodes)

    lines = [
        r"\documentclass[11pt,a4paper]{article}",
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage[french]{babel}",
        r"\usepackage{geometry}",
        r"\usepackage{amsmath,amssymb}",
        r"\usepackage{array,booktabs,longtable}",
        r"\usepackage{lmodern}",
        r"\usepackage{microtype}",
        _latex_cognitive_macros(),
        r"\geometry{margin=2.2cm}",
        r"\setlength{\parindent}{0pt}",
        r"\setlength{\parskip}{0.55em}",
        r"\title{\textbf{Étude des registres du graphe cognitif}}",
        r"\date{}",
        r"\begin{document}",
        r"\maketitle",
        _latex_reference_system(graph),
        r"\section{Expression canonique du problème}",
        poser_expression_canonique(graph),
        r"\section{Expression canonique étendue}",
        poser_expression_canonique_etendue(graph),
    ]

    displayed_registers = set()
    for register in _visible_register_order(show_homeostasie, show_critique):
        definition = REGISTER_DEFINITIONS[register]
        register_nodes = grouped.get(register, [])

        lines.extend(
            [
                rf"\section{{{_latex_escape(definition['title'])}}}",
                rf"\textbf{{Statut :}} {_latex_escape(definition['status'])}",
                "",
                rf"\textbf{{Symbole :}} \({definition['symbol']}\)",
                "",
                rf"\textbf{{Définition :}} {_latex_definition(definition)}",
                "",
                r"\subsection*{Décomposition canonique}",
                _latex_canonical_table(definition),
                r"\subsection*{Instanciation dans le graphe}",
                _latex_graph_nodes_table(register_nodes, notes),
            ]
        )
        displayed_registers.add(register)

    unknown_registers = sorted(set(grouped) - displayed_registers)
    if unknown_registers:
        lines.append(r"\section{Registres non définis dans la nomenclature canonique}")
        for register in unknown_registers:
            lines.extend(
                [
                    rf"\subsection*{{{_latex_escape(register)}}}",
                    _latex_graph_nodes_table(grouped[register], notes),
                ]
            )

    lines.append(r"\end{document}")
    return "\n".join(lines) + "\n"


def afficher_registres_pdf(
    graph,
    node_notes=None,
    output_dir="graph_registres_pdf",
    tex_filename="main.tex",
    build_pdf_script="tools/build_pdf.py",
    python_executable=None,
    compile_pdf=True,
    show_homeostasie=None,
    show_critique=None,
):
    """Generate the LaTeX/PDF version of the register analysis.

    The LaTeX file is written first, then ``tools/build_pdf.py`` is called to
    compile the folder when ``compile_pdf`` is true.
    """

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    tex_path = output_path / tex_filename
    tex_path.write_text(
        _render_registres_latex(
            graph,
            node_notes,
            show_homeostasie=show_homeostasie,
            show_critique=show_critique,
        ),
        encoding="utf-8",
    )

    if not compile_pdf:
        return tex_path

    script_path = Path(build_pdf_script)
    if not script_path.is_absolute():
        script_path = Path.cwd() / script_path

    command = [
        python_executable or sys.executable,
        str(script_path),
        str(output_path),
        "--main",
        tex_path.name,
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"Generation PDF echouee: {message}")

    return tex_path.with_suffix(".pdf")


display_registers = show_registres


# ============================================================
# REUSABLE ANALYSIS FUNCTIONS
# ============================================================

@dataclass(frozen=True)
class MatrixResult:
    """Dense adjacency matrix plus the node order used for rows and columns."""

    nodes: tuple[str, ...]
    matrix: tuple[tuple[int, ...], ...]
    edges: tuple[tuple[str, str, str, str], ...]


@dataclass(frozen=True)
class OperationRecord:
    """Canonical operation inferred from graph topology."""

    inputs: tuple[str, ...]
    operator: str
    outputs: tuple[str, ...]


DEFAULT_CANONICAL_CHAINS = (
    (
        r"\eta_j",
        (
            (r"\ExtX", "X"),
            (r"\PopX", r"\alpha_X"),
            (r"\VSN", r"\alpha_X^{\mathrm{sel}}"),
            (r"\EncTr", r"\beta_{Tr}"),
            (r"\mathcal{G}(\cdot,s_t)", r"\eta'_s"),
        ),
    ),
    (
        r"\beta_{Tr}",
        ((r"\DecTr", r"\tilde{\alpha}_X^{\mathrm{sel}}"),),
    ),
    (
        r"\beta_{Tr}",
        (
            (r"\XGBPi", r"\beta_{XGB_{\Pi}}"),
            (r"\AopTau", r"\gamma_{\hat{y}}"),
        ),
    ),
)

DEFAULT_EXTENDED_CHAINS = (
    *DEFAULT_CANONICAL_CHAINS,
    (
        r"(\gamma_{\hat{y}},\tilde{\alpha}_X^{\mathrm{sel}},\alpha_X^{\mathrm{sel}},\alpha_X,Y)",
        ((r"\Critic", "m"),),
    ),
    (
        "m",
        (
            (r"\ScoreBase", "z_H"),
            (r"\ScoreOp", "s_H"),
        ),
    ),
    (
        "s_H",
        ((r"\OptunaH", r"H_{\vartheta^\star}"),),
    ),
    (
        r"H_{\vartheta^\star}",
        (
            (
                r"\curvearrowright",
                r"\bigl(\VSN,\EncTr,\DecTr,\XGBPi,\AopTau\bigr)",
            ),
        ),
    ),
)


def recuperer_registres(graph, affichage=False, latex_path=None, output=print):
    """Function 1: return graph nodes grouped by register.

    Returns:
        dict[register, list[dict]] with node name, label, style, expression and
        human note when available.
    """

    grouped = _group_nodes_by_register(graph)
    if affichage:
        output(_render_registers_terminal(grouped))
    if latex_path:
        _write_latex(
            latex_path,
            "Registres détectés dans le graphe",
            _render_registers_latex(grouped),
        )
    return grouped


def generer_tableaux_registres(
    graph,
    registres,
    affichage=False,
    latex_path=None,
    output=print,
):
    """Function 2: generate symbolic human-readable tables for registers.

    Known canonical registers use REGISTER_DEFINITIONS. Unknown registers are
    built from the graph nodes themselves.
    """

    grouped = _group_nodes_by_register(graph)
    tables = {}
    for register in registres:
        if register in REGISTER_DEFINITIONS:
            definition = REGISTER_DEFINITIONS[register]
            tables[register] = {
                "symbol": definition["symbol"],
                "title": definition["title"],
                "rows": tuple(definition["rows"]),
            }
        else:
            rows = tuple(
                (node["label"].strip("$"), node["note"] or node["name"])
                for node in grouped.get(register, [])
            )
            tables[register] = {
                "symbol": register,
                "title": f"Registre {register}",
                "rows": rows,
            }

    if affichage:
        output(_render_register_tables_terminal(tables))
    if latex_path:
        _write_latex(
            latex_path,
            "Tableaux symboliques des registres",
            _render_register_tables_latex(tables),
        )
    return tables


def poser_expression_canonique(
    graph,
    chaines=None,
    affichage=False,
    latex_path=None,
    output=print,
):
    """Function 3: render the canonical expression of the problem."""

    if chaines is not None:
        text = "\n".join(
            [
                "La chaîne canonique du problème s'écrit :",
                _render_aligned_chains(tuple(chaines)),
            ]
        )
    else:
        records = _operation_records(graph, scope="base")
        text = "\n".join(
            [
                (
                    "La chaîne canonique du problème est générée depuis les "
                    "blocs opératoires réellement présents dans le graphe "
                    "visible :"
                ),
                _render_operation_records(records),
            ]
        )
    if affichage:
        output(text)
    if latex_path:
        _write_latex(latex_path, "Expression canonique du problème", text)
    return text


def poser_expression_canonique_etendue(
    graph,
    chaines=None,
    affichage=False,
    latex_path=None,
    output=print,
):
    """Function 5: add critic, reflexive score and homeostasis to the chain."""

    if chaines is not None:
        chains = tuple(chaines)
        text = "\n".join(
            [
                (
                    "Nous introduisons maintenant le registre critique, le registre "
                    "réflexe de valuation métrique, puis l'homéostasie."
                ),
                "",
                "La chaîne canonique étendue devient alors :",
                _render_aligned_chains(chains),
                "",
                _render_graph_system_summary(graph),
            ]
        )
    else:
        extension_records = list(_operation_records(graph, scope="extended"))
        critique_records = []
        valuation_records = []
        for record in extension_records:
            operator_nodes = [
                name
                for name in _operator_node_names(graph)
                if _node_symbol(graph, name) == record.operator
            ]
            is_critique = any(
                _node_register_name(graph, name) == CRITIQUE_REGISTER
                for name in operator_nodes
            )
            if is_critique:
                critique_records.append(record)
            else:
                valuation_records.append(record)

        metric_record = _metric_aggregation_record(graph)
        control_records = _control_feedback_records(graph)
        all_records = tuple(critique_records)
        if metric_record is not None:
            all_records += (metric_record,)
        all_records += tuple(valuation_records) + tuple(control_records)

        text = "\n".join(
            [
                (
                    "Nous introduisons maintenant le registre critique, le registre "
                    "réflexe de valuation métrique, puis l'homéostasie. Cette "
                    "extension est elle aussi déduite du graphe visible :"
                ),
                _render_operation_records(all_records),
                "",
                (
                    r"Ici \(m\) désigne l'agrégation des métriques critiques "
                    r"effectivement produites par les blocs \(\mathcal{C}_{r}\) "
                    r"du graphe."
                ),
                "",
                _render_graph_system_summary(graph),
            ]
        )
    if affichage:
        output(text)
    if latex_path:
        _write_latex(latex_path, "Expression canonique étendue", text)
    return text


def generer_matrice_graphe(
    graph,
    affichage=False,
    latex_path=None,
    output=print,
    dense_latex_limit=18,
):
    """Function 6: return the graph adjacency matrix."""

    result = _build_matrix(graph)
    if affichage:
        output(_render_matrix_terminal(result))
    if latex_path:
        _write_latex(
            latex_path,
            "Matrice associée au graphe",
            _render_matrix_latex(result, dense_latex_limit=dense_latex_limit),
        )
    return result


def generer_matrice_registre(
    graph,
    registre,
    affichage=False,
    latex_path=None,
    output=print,
    dense_latex_limit=24,
):
    """Function 7: return the induced adjacency matrix for one register."""

    result = _build_matrix(graph, registre=registre)
    if affichage:
        output(_render_matrix_terminal(result, title=f"Matrice du registre {registre}"))
    if latex_path:
        _write_latex(
            latex_path,
            f"Matrice du registre {registre}",
            _render_matrix_latex(result, dense_latex_limit=dense_latex_limit),
        )
    return result



def _graph_edges(graph):
    if isinstance(graph, dict):
        return tuple(graph.get("edges", ()))
    return ()



def _group_nodes_by_register(graph):
    nodes = _graph_nodes(graph)
    notes = graph.get("node_notes", {}) if isinstance(graph, dict) else {}
    grouped = {}
    for name, node in nodes.items():
        parts = _node_parts(node)
        record = {
            "name": name,
            "label": str(parts["label"]),
            "style": str(parts["block_style"]),
            "register": str(parts["register"]),
            "expression": str(parts["math_expression"]),
            "note": str(notes.get(name, "")),
        }
        grouped.setdefault(record["register"], []).append(record)
    return dict(sorted(grouped.items(), key=lambda item: _register_sort_key(item[0])))


def _register_sort_key(register):
    try:
        return (0, REGISTER_ORDER.index(register), register)
    except ValueError:
        return (1, len(REGISTER_ORDER), register)


def _render_registers_terminal(grouped):
    lines = ["Registres détectés dans le graphe"]
    for register, records in grouped.items():
        lines.extend(["", f"- {register} ({len(records)} noeud(s))"])
        for record in records:
            note = f" : {record['note']}" if record["note"] else ""
            lines.append(f"  {record['name']} | {record['label']} | {record['style']}{note}")
    return "\n".join(lines)


def _render_registers_latex(grouped):
    lines = [
        r"\begin{longtable}{@{}p{0.16\linewidth}p{0.18\linewidth}p{0.20\linewidth}p{0.14\linewidth}p{0.24\linewidth}@{}}",
        r"\toprule",
        r"\textbf{Registre} & \textbf{Noeud} & \textbf{Symbole} & \textbf{Style} & \textbf{Explication} \\",
        r"\midrule",
    ]
    for register, records in grouped.items():
        for record in records:
            lines.append(
                " & ".join(
                    [
                        _latex_escape(register),
                        _latex_escape(record["name"]),
                        _latex_label(record["label"]),
                        _latex_escape(record["style"]),
                        _latex_escape(record["note"]),
                    ]
                )
                + r" \\"
            )
    lines.extend([r"\bottomrule", r"\end{longtable}"])
    return "\n".join(lines)


def _render_register_tables_terminal(tables):
    lines = []
    for table in tables.values():
        lines.extend([f"{table['title']} ({table['symbol']})", "-" * 72])
        for symbol, description in table["rows"]:
            lines.append(f"{symbol} | {description}")
        lines.append("")
    return "\n".join(lines).rstrip()


def _render_register_tables_latex(tables):
    lines = []
    for table in tables.values():
        lines.extend(
            [
                rf"\subsection*{{{_latex_escape(table['title'])}}}",
                r"\[",
                table["symbol"],
                r"=",
                r"\left(",
                r"\begin{array}{c|l}",
            ]
        )
        for symbol, description in table["rows"]:
            lines.append(
                rf"{_latex_math_symbol(symbol)} & {_latex_description_cell(description)} \\"
            )
        lines.extend([r"\end{array}", r"\right)", r"\]", ""])
    return "\n".join(lines).rstrip() + "\n"


def _latex_math_symbol(value):
    text = str(value).strip()
    return "0" if text == "0" else text


def _latex_description_cell(value):
    text = str(value).strip()
    if not text:
        return ""

    first_latex = text.find("\\")
    if first_latex == -1:
        return rf"\text{{{_latex_escape_for_text(text)}}}"

    prefix = text[:first_latex]
    math_tail = text[first_latex:]
    return rf"\text{{{_latex_escape_for_text(prefix)}}}{math_tail}"


def _latex_escape_for_text(value):
    replacements = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
    }
    return "".join(replacements.get(char, char) for char in str(value))


def _render_aligned_chains(chains):
    rendered = []
    for index, chain in enumerate(chains, start=1):
        if index > 1:
            rendered.append(r"\\[1em]")
        start, transitions = chain
        rendered.extend([rf"({index})\quad", rf"&{start}"])
        for operator, target in transitions:
            if operator == r"\curvearrowright":
                rendered.extend([operator, target])
            else:
                rendered.extend([rf"\xrightarrow{{{operator}}}", target])

    return "\n".join([r"\[", r"\begin{aligned}", *rendered, r"\end{aligned}", r"\]"])


def _operator_node_names(graph):
    nodes = _graph_nodes(graph)
    return tuple(
        name
        for name, node in nodes.items()
        if str(_node_parts(node)["block_style"]) in OPERATOR_NODE_STYLES
    )


def _latex_math_atom(value):
    text = str(value).strip()
    if text.startswith("$") and text.endswith("$"):
        text = text[1:-1].strip()
    if text.startswith(r"\(") and text.endswith(r"\)"):
        text = text[2:-2].strip()
    return text or r"\varnothing"


def _node_symbol(graph, node_name):
    node = _graph_nodes(graph).get(node_name)
    if node is None:
        return _latex_math_atom(node_name)
    return _latex_math_atom(_node_parts(node)["label"])


def _node_register_name(graph, node_name):
    node = _graph_nodes(graph).get(node_name)
    if node is None:
        return ""
    return str(_node_parts(node)["register"])


def _node_style_name(graph, node_name):
    node = _graph_nodes(graph).get(node_name)
    if node is None:
        return ""
    return str(_node_parts(node)["block_style"])


def _dedupe_preserve(values):
    seen = set()
    result = []
    for value in values:
        if value in seen:
            continue
        seen.add(value)
        result.append(value)
    return tuple(result)


def _edge_allowed_for_base(graph, edge):
    source, target, kind, _label = edge
    if kind in {CONTROL_EDGE_KIND, CRITIQUE_EDGE_KIND, SUPERVISION_EDGE_KIND}:
        return False
    hidden_registers = {CRITIQUE_REGISTER, HOMEOSTASIS_REGISTER}
    if _node_register_name(graph, source) in hidden_registers:
        return False
    if _node_register_name(graph, target) in hidden_registers:
        return False
    return True


def _edge_maps(graph, edge_filter=None):
    incoming = {}
    outgoing = {}
    for edge in _graph_edges(graph):
        if edge_filter is not None and not edge_filter(edge):
            continue
        source, target, _kind, _label = edge
        incoming.setdefault(target, []).append(edge)
        outgoing.setdefault(source, []).append(edge)
    return incoming, outgoing


def _reachable_from(starts, outgoing):
    seen = set(starts)
    frontier = list(starts)
    while frontier:
        node = frontier.pop()
        for _source, target, _kind, _label in outgoing.get(node, []):
            if target in seen:
                continue
            seen.add(target)
            frontier.append(target)
    return seen


def _ancestors_of(starts, incoming):
    seen = set(starts)
    frontier = list(starts)
    while frontier:
        node = frontier.pop()
        for source, _target, _kind, _label in incoming.get(node, []):
            if source in seen:
                continue
            seen.add(source)
            frontier.append(source)
    return seen


def _extension_path_nodes(graph):
    nodes = _graph_nodes(graph)
    if not nodes:
        return set()

    incoming, outgoing = _edge_maps(
        graph,
        edge_filter=lambda edge: edge[2] != CONTROL_EDGE_KIND,
    )
    critic_nodes = {
        name for name in nodes if _node_register_name(graph, name) == CRITIQUE_REGISTER
    }
    homeostasis_nodes = {
        name for name in nodes if _node_register_name(graph, name) == HOMEOSTASIS_REGISTER
    }
    if not critic_nodes or not homeostasis_nodes:
        return set()

    return _reachable_from(critic_nodes, outgoing) & _ancestors_of(homeostasis_nodes, incoming)


def _operator_inputs_outputs(graph, node_name, incoming, outgoing, include_control_outputs=False):
    input_nodes = _dedupe_preserve(source for source, _target, _kind, _label in incoming.get(node_name, []))
    output_edges = [
        edge
        for edge in outgoing.get(node_name, [])
        if include_control_outputs or edge[2] != CONTROL_EDGE_KIND
    ]
    output_nodes = _dedupe_preserve(target for _source, target, _kind, _label in output_edges)
    return input_nodes, output_nodes


def _input_symbol_for_node(graph, node_name, incoming):
    symbol = _node_symbol(graph, node_name)
    if _node_style_name(graph, node_name) != "function":
        return symbol

    upstream_nodes = _dedupe_preserve(source for source, _target, _kind, _label in incoming.get(node_name, []))
    if not upstream_nodes:
        return symbol

    upstream_symbols = tuple(_node_symbol(graph, upstream) for upstream in upstream_nodes)
    return rf"{symbol}\bigl({_latex_symbol_list(upstream_symbols)}\bigr)"


def _operation_records(graph, scope="base"):
    nodes = _graph_nodes(graph)
    if not nodes:
        return ()

    extension_nodes = _extension_path_nodes(graph)
    if scope == "base":
        incoming, outgoing = _edge_maps(
            graph,
            edge_filter=lambda edge: _edge_allowed_for_base(graph, edge),
        )
    else:
        incoming, outgoing = _edge_maps(graph)

    records = []
    for node_name, node in nodes.items():
        parts = _node_parts(node)
        if str(parts["block_style"]) not in OPERATOR_NODE_STYLES:
            continue

        register = str(parts["register"])
        include_control_outputs = False
        if scope == "base":
            if register in {CRITIQUE_REGISTER, HOMEOSTASIS_REGISTER}:
                continue
            if node_name in extension_nodes:
                continue
        else:
            if node_name not in extension_nodes and register not in {CRITIQUE_REGISTER, HOMEOSTASIS_REGISTER}:
                continue
            include_control_outputs = register == HOMEOSTASIS_REGISTER

        input_nodes, output_nodes = _operator_inputs_outputs(
            graph,
            node_name,
            incoming,
            outgoing,
            include_control_outputs=include_control_outputs,
        )
        if not input_nodes or not output_nodes:
            continue

        records.append(
            OperationRecord(
                inputs=tuple(_input_symbol_for_node(graph, name, incoming) for name in input_nodes),
                operator=_node_symbol(graph, node_name),
                outputs=tuple(_node_symbol(graph, name) for name in output_nodes),
            )
        )

    return tuple(records)


def _metric_aggregation_record(graph):
    nodes = _graph_nodes(graph)
    if "m" not in nodes:
        return None

    incoming, _outgoing = _edge_maps(
        graph,
        edge_filter=lambda edge: _node_register_name(graph, edge[0]) == CRITIQUE_REGISTER,
    )
    input_nodes = _dedupe_preserve(source for source, _target, _kind, _label in incoming.get("m", []))
    if not input_nodes:
        return None

    return OperationRecord(
        inputs=tuple(_node_symbol(graph, name) for name in input_nodes),
        operator=r"\oplus_{\mathcal{C}_{r}}",
        outputs=(_node_symbol(graph, "m"),),
    )


def _control_feedback_records(graph):
    _incoming, outgoing = _edge_maps(
        graph,
        edge_filter=lambda edge: edge[2] == CONTROL_EDGE_KIND,
    )
    records = []
    for source in _graph_nodes(graph):
        if _node_register_name(graph, source) != HOMEOSTASIS_REGISTER:
            continue
        if _node_style_name(graph, source) != "circle":
            continue
        targets = _dedupe_preserve(target for _source, target, _kind, _label in outgoing.get(source, []))
        if not targets:
            continue
        records.append(
            OperationRecord(
                inputs=(_node_symbol(graph, source),),
                operator=r"\curvearrowright",
                outputs=tuple(_node_symbol(graph, target) for target in targets),
            )
        )
    return tuple(records)


def _latex_symbol_list(symbols):
    symbols = tuple(symbols)
    if not symbols:
        return r"\varnothing"
    if len(symbols) == 1:
        return symbols[0]
    if len(symbols) <= 4:
        return r"\bigl(" + ", ".join(symbols) + r"\bigr)"

    rows = []
    for start in range(0, len(symbols), 4):
        rows.append(", ".join(symbols[start : start + 4]))
    return r"\left(\begin{array}{c}" + r" \\ ".join(rows) + r"\end{array}\right)"


def _render_operation_records(records, start_index=1, chunk_size=10):
    records = tuple(records)
    if not records:
        return r"\textit{Aucune opération canonique détectée dans le graphe visible.}"

    chunks = []
    for chunk_start in range(0, len(records), chunk_size):
        rendered = []
        for offset, record in enumerate(records[chunk_start : chunk_start + chunk_size]):
            if offset > 0:
                rendered.append(r"\\[0.65em]")
            index = start_index + chunk_start + offset
            inputs = _latex_symbol_list(record.inputs)
            outputs = _latex_symbol_list(record.outputs)
            if record.operator == r"\curvearrowright":
                rendered.extend([rf"({index})\quad", rf"&{inputs} \curvearrowright {outputs}"])
            else:
                rendered.extend(
                    [
                        rf"({index})\quad",
                        rf"&{inputs} \xrightarrow{{{record.operator}}} {outputs}",
                    ]
                )
        chunks.append("\n".join([r"\[", r"\begin{aligned}", *rendered, r"\end{aligned}", r"\]"]))
    return "\n\n".join(chunks)


def _render_graph_system_summary(graph):
    nodes = _graph_nodes(graph)
    edges = _graph_edges(graph)
    registers = sorted({str(_node_parts(node)["register"]) for node in nodes.values()})
    return "\n".join(
        [
            "On obtient ainsi le système étendu instancié par le graphe :",
            r"\[",
            r"\mathfrak{S}^{H}_{\mathcal{G}}",
            r"=",
            r"\bigl(",
            r"\mathcal{N}_{\mathcal{G}},",
            r"\mathcal{E}_{\mathcal{G}},",
            r"\mathcal{O}_{\mathcal{G}},",
            r"\mathcal{R}_{\mathcal{G}},",
            r"\mathcal{J}_{H}",
            r"\bigr),",
            r"\]",
            (
                rf"avec \(|\mathcal{{N}}_{{\mathcal{{G}}}}|={len(nodes)}\), "
                rf"\(|\mathcal{{E}}_{{\mathcal{{G}}}}|={len(edges)}\) et "
                rf"\(\mathcal{{R}}_{{\mathcal{{G}}}}\) composé des registres "
                rf"{_latex_escape(', '.join(registers))}."
            ),
        ]
    )


def _build_matrix(graph, registre=None):
    nodes = _graph_nodes(graph)
    if registre is None:
        selected_nodes = tuple(nodes.keys())
    else:
        selected_nodes = tuple(
            name
            for name, node in nodes.items()
            if str(_node_parts(node)["register"]) == registre
        )

    index = {name: position for position, name in enumerate(selected_nodes)}
    matrix = [[0 for _ in selected_nodes] for _ in selected_nodes]
    selected_edges = []
    for source, target, kind, label in _graph_edges(graph):
        if source not in index or target not in index:
            continue
        matrix[index[source]][index[target]] += 1
        selected_edges.append((source, target, kind, str(label)))

    return MatrixResult(
        nodes=selected_nodes,
        matrix=tuple(tuple(row) for row in matrix),
        edges=tuple(selected_edges),
    )


def _render_matrix_terminal(result, title="Matrice associée au graphe"):
    lines = [title, f"{len(result.nodes)} noeud(s), {len(result.edges)} transition(s) internes"]
    if not result.nodes:
        return "\n".join(lines + ["Aucun noeud."])

    if len(result.nodes) <= 12:
        width = max(3, min(14, max(len(name) for name in result.nodes)))
        header = " " * (width + 1) + " ".join(name[:width].rjust(width) for name in result.nodes)
        lines.append(header)
        for name, row in zip(result.nodes, result.matrix):
            values = " ".join(str(value).rjust(width) for value in row)
            lines.append(f"{name[:width].ljust(width)} {values}")
        return "\n".join(lines)

    lines.append("Matrice dense trop large pour un affichage lisible ; vue creuse :")
    for source, target, kind, label in result.edges:
        lines.append(f"- {source} -> {target} | {kind} | {label}")
    return "\n".join(lines)


def _render_matrix_latex(result, dense_latex_limit=18):
    if not result.nodes:
        return r"\textit{Aucun noeud dans cette matrice.}"

    if len(result.nodes) > dense_latex_limit:
        return _render_sparse_edges_latex(result)

    header = " & " + " & ".join(_latex_escape(node) for node in result.nodes) + r" \\"
    lines = [
        r"\[",
        r"\begin{array}{c|" + "c" * len(result.nodes) + "}",
        header,
        r"\hline",
    ]
    for node, row in zip(result.nodes, result.matrix):
        values = " & ".join(str(value) for value in row)
        lines.append(rf"{_latex_escape(node)} & {values} \\")
    lines.extend([r"\end{array}", r"\]"])
    return "\n".join(lines)


def _render_sparse_edges_latex(result):
    lines = [
        rf"\textit{{Matrice de {len(result.nodes)} noeuds trop large ; représentation creuse des {len(result.edges)} transitions non nulles.}}",
        "",
        r"\begin{longtable}{@{}p{0.28\linewidth}p{0.28\linewidth}p{0.14\linewidth}p{0.22\linewidth}@{}}",
        r"\toprule",
        r"\textbf{Source} & \textbf{Cible} & \textbf{Type} & \textbf{Label} \\",
        r"\midrule",
    ]
    for source, target, kind, label in result.edges:
        lines.append(
            " & ".join(
                [
                    _latex_escape(source),
                    _latex_escape(target),
                    _latex_escape(kind),
                    _latex_escape(label),
                ]
            )
            + r" \\"
        )
    lines.extend([r"\bottomrule", r"\end{longtable}"])
    return "\n".join(lines)


def _write_latex(path, title, body):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_latex_document(title, body), encoding="utf-8")
    return path


def _latex_document(title, body):
    return "\n".join(
        [
            r"\documentclass[11pt,a4paper]{article}",
            r"\usepackage[utf8]{inputenc}",
            r"\usepackage[T1]{fontenc}",
            r"\usepackage[french]{babel}",
            r"\usepackage{geometry}",
            r"\usepackage{amsmath,amssymb,array,booktabs,longtable}",
            r"\usepackage{lmodern}",
            r"\usepackage{microtype}",
            _latex_cognitive_macros(),
            r"\geometry{margin=2.2cm}",
            r"\setlength{\parindent}{0pt}",
            r"\setlength{\parskip}{0.55em}",
            rf"\title{{\textbf{{{_latex_escape(title)}}}}}",
            r"\date{}",
            r"\begin{document}",
            r"\maketitle",
            body,
            r"\end{document}",
            "",
        ]
    )


__all__ = [
    "REGISTER_DEFINITIONS",
    "REGISTER_ORDER",
    "filter_graph_display",
    "show_registres",
    "afficher_registres_pdf",
    "display_registers",
    "MatrixResult",
    "recuperer_registres",
    "generer_tableaux_registres",
    "poser_expression_canonique",
    "poser_expression_canonique_etendue",
    "generer_matrice_graphe",
    "generer_matrice_registre",
]
