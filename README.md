# Compilateur cognitif

Ce dossier contient les outils pour définir un graphe cognitif, le rendre en HTML/PNG, le valider avec le compilateur de lois, puis générer une visualisation de type machine à états/Mealy.

Les commandes ci-dessous sont à lancer depuis la racine du dépôt :

```bash
git clone https://github.com/cog-ai-intheshell/cog-compilator.git
cd cog-compilator
```

## Créer Un Graphe

Un graphe est un fichier Python qui expose une fonction `build_graph()`.

Exemples existants :

```text
main-v3.py
main-simple.py
```

La fonction `build_graph()` doit retourner un dictionnaire contenant au minimum :

```python
return {
    "nodes": nodes,
    "edges": edges,
    "node_types": node_types,
    "node_notes": node_notes,
    "positions": positions,
    "base_positions": base_pos,
    "edge_draw_params": edge_draw_params,
}
```

Structure minimale :

```python
from graph_library import scale_positions


def build_graph():
    nodes = {
        "eta_market": (r"$\eta$", "circle", "phenomenal", "source marche"),
        "DataGathering": (r"$\mathrm{Data\ gathering}$", "rectangle", "perception", "collecte"),
        "alpha_X": (r"$\alpha_X$", "circle", "perception", "etat perceptif"),
    }

    node_types = {
        "eta_market": "eta",
        "alpha_X": "alpha",
    }

    edges = [
        ("eta_market", "DataGathering", "perception", r"$Per$"),
        ("DataGathering", "alpha_X", "perception", r"$\alpha_X$"),
    ]

    base_pos = {
        "eta_market": (0.0, 2.0),
        "DataGathering": (0.0, 1.0),
        "alpha_X": (0.0, 0.0),
    }

    return {
        "nodes": nodes,
        "node_types": node_types,
        "edges": edges,
        "node_notes": {key: key for key in nodes},
        "positions": scale_positions(base_pos),
        "base_positions": base_pos,
        "edge_draw_params": {},
    }
```

Chaque noeud a la forme :

```python
"nom_du_noeud": (label_latex, style, registre, explication)
```

Styles fréquents :

```text
circle      état / variable
rectangle   opération
factor      bloc appris ou automatisme type NAND
function    fonction/règle
```

Registres fréquents :

```text
phenomenal
perception
cognition
automatisme
reflexe
action
memory
critique
homeostasie
state
```

Types atomiques pour `node_types` :

```text
eta
eta_other
eta_subj
eta_bar
alpha
beta
gamma
m
S
vartheta
f
M
```

## Générer Le Graphe

Pour générer le graphe complet :

```bash
python3 main-v3.py
```

Pour générer le graphe simple TimeFM + XGB :

```bash
python3 main-simple.py
```

Ces commandes génèrent :

```text
interactive_cognitive_training_graph.html
interactive_simple_timefm_xgb_graph.html
graph_registres_pdf/main.tex
graph_registres_simple_pdf/main.tex
```

Elles essaient aussi de générer un PNG via `graph_library.render_graph()`.

Sorties PNG attendues :

```text
clean_cognitive_training_graph.png
clean_simple_timefm_xgb_graph.png
```

Si `matplotlib` n’est pas installé, le script affiche :

```text
PNG skipped: matplotlib is not installed in this Python environment.
```

Dans ce cas, l’HTML et le TeX sont quand même générés.

## Lancer La Compilation

Le compilateur vérifie que les transitions du graphe respectent les lois définies dans :

```text
lois-transitions.yaml
```

Compiler le graphe complet :

```bash
python3 compil-cog.py main-v3.py --trace --all
```

Compiler le graphe simple :

```bash
python3 compil-cog.py main-simple.py --trace --all
```

Version courte sans trace :

```bash
python3 compil-cog.py main-simple.py
```

Résultat attendu :

```text
Compilation reussie. N noeud(s) operateur compiles.
```

## Générer La Machine À États

La visualisation Mealy se génère avec :

```bash
python3 mealy_homeostasie.py
```

Par défaut, cette commande utilise :

```text
main-v3.py
```

Pour choisir explicitement le graphe source :

```bash
python3 mealy_homeostasie.py main-v3.py
```

Pour générer une machine Mealy sur le graphe simple :

```bash
python3 mealy_homeostasie.py main-simple.py -o mealy_homeostasie_simple.html
```

Sorties typiques :

```text
mealy_homeostasie.html
mealy_homeostasie_simple.html
```

## Résumé Des Commandes

```bash
# Graphe complet
python3 main-v3.py
python3 compil-cog.py main-v3.py --trace --all
python3 mealy_homeostasie.py main-v3.py

# Graphe simple
python3 main-simple.py
python3 compil-cog.py main-simple.py --trace --all
python3 mealy_homeostasie.py main-simple.py -o mealy_homeostasie_simple.html
```
