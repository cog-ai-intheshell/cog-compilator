"""Rendering library for the cognitive graph."""

import html
import json
from pathlib import Path

# ============================================================
# DISPLAY CONFIGURATION
# ============================================================

OUTPUT_PATH = "clean_cognitive_training_graph.png"  # PNG file written by render_graph.

# Multiplies all block coordinates and the figure size. Increase it to make the graph airier.
LAYOUT_SPACING_RATIO = 2.0

SHOW_EDGE_LABELS = False  # Show mathematical labels on arrows.
SHOW_NODE_NOTES = True  # Show explanatory comments below blocks.
SHOW_REGISTER_LEGEND = False  # Show the optional register legend on the right.
SHOW_HOMEOSTASIE = True  # Show homeostatic nodes, vartheta nodes, and control edges.
SHOW_CRITIQUE = True  # Show critique-register nodes and critic edges.

FONT_FAMILY = "serif"  # Main font family used for all graph text.
FONT_SIZE_NODE = 18  # Font size inside states and operators.
FONT_SIZE_EDGE = 11  # Font size of arrow labels.
FONT_SIZE_NOTE = 10  # Font size of explanatory comments below blocks.
FONT_SIZE_LEGEND = 11  # Font size inside legend items.
FONT_SIZE_LEGEND_TITLE = 13  # Font size of the legend title.
FONT_SIZE_PHRASE = 12  # Font size for phrase-only graph blocks.
NOTE_FONTSTYLE = "italic"  # Style of explanatory comments.
PHRASE_FONTSTYLE = "italic"  # Style of phrase-only graph blocks.
LEGEND_TITLE_WEIGHT = "bold"  # Weight of the legend title.

BASE_FIGSIZE = (28, 18)  # Base figure size in inches before spacing ratio.
DPI = 300  # PNG resolution.

STATE_CIRCLE_RADIUS = 0.60  # Fixed radius shared by all state circles.
STATE_LINEWIDTH = 2.0  # Border thickness of state circles.

BOX_PAD = 0.2  # Inner padding of operator boxes.
BOX_RADIUS = 0.10  # Corner radius of operator boxes and legend items.
BOX_LINEWIDTH = 1.75  # Border thickness of operator boxes.

FACTOR_WIDTH = 2.0  # Width of factor/NAND-style predictive blocks.
FACTOR_HEIGHT = 1.50  # Height of factor/NAND-style predictive blocks.
FACTOR_LINEWIDTH = 1.35  # Border thickness of factor/NAND-style predictive blocks.

ARROW_BLOCK_GAP = 0.00  # Gap in data units between arrows and block borders.
LABEL_BBOX_ALPHA = 0.90  # Opacity of the white background behind arrow labels.
LABEL_BBOX_PAD = 1.7  # Padding of the white background behind arrow labels.
NODE_NOTE_OFFSET_Y = -0.58  # Vertical offset for notes under operator boxes.
NODE_NOTE_GAP = 0.18  # Gap between a state circle and its note.

LEGEND_X = 12.6  # Manual legend x-position when automatic positioning is disabled.
LEGEND_Y = 6.9  # Manual legend y-position when automatic positioning is disabled.
LEGEND_WIDTH = 4.5  # Width reserved in the canvas for the legend.
LEGEND_LINE_HEIGHT = 0.72  # Vertical spacing between legend items.
LEGEND_BOX_PAD = 0.30  # Inner padding of legend item boxes.
LEGEND_AUTO_POSITION = True  # Place the legend just to the right of the graph.
LEGEND_X_GAP = 1.2  # Horizontal gap between graph and automatic legend.

X_MARGIN_LEFT = 2.2  # Extra left margin around the graph.
X_MARGIN_RIGHT = 1.6  # Extra right margin around the graph or legend.
Y_MARGIN_BOTTOM = 1.2  # Extra bottom margin around the graph.
Y_MARGIN_TOP = 1.2  # Extra top margin around the graph.

COLOR_BACKGROUND = "#FFFFFF"  # Figure and axes background color.
COLOR_INK = "#111827"  # Main text color.
COLOR_NOTE = "#6B7280"  # Explanatory comment color.
COLOR_PHRASE = "#374151"  # Text color for phrase-only graph blocks.
COLOR_LABEL_BBOX = "#FFFFFF"  # Background color behind arrow labels.
COLOR_LABEL_EDGE = "none"  # Border color behind arrow labels.
COLOR_LEGEND_TITLE = "#111827"  # Legend title color.

COLOR_EDGE_INFORMATION = "#1F2937"  # Main information-flow arrow color.
COLOR_EDGE_PERCEPTION = "#047857"  # Perceptive-flow arrow color.
COLOR_EDGE_SUPERVISION = "#111827"  # Supervision arrow color.
COLOR_EDGE_CRITIC = "#7F1D1D"  # Critic-flow arrow color.
COLOR_EDGE_REFLEX = "#92400E"  # Reflexive-scoring arrow color.
COLOR_EDGE_CONTROL = "#6B7280"  # Homeostatic-control arrow color.
COLOR_EDGE_GENERATION = "#5B21B6"  # Internal-generation arrow color.
COLOR_EDGE_STM = "#0F766E"  # Short-term-memory arrow color.
COLOR_EDGE_LTM = "#0891B2"  # Long-term-memory arrow color.
COLOR_EDGE_ACTION = "#C2410C"  # Action-flow arrow color.

NODE_PALETTES = {
    "phenomenal": {
        "face": "#EEF2FF",
        "edge": "#4338CA",
    },
    "perception": {
        "face": "#ECFDF5",
        "edge": "#047857",
    },
    "memory": {
        "face": "#F0FDFA",
        "edge": "#0F766E",
    },
    "cognition": {
        "face": "#F5F3FF",
        "edge": "#7C3AED",
    },
    "automatisme": {
        "face": "#EFF6FF",
        "edge": "#1D4ED8",
    },
    "action": {
        "face": "#FFF7ED",
        "edge": "#C2410C",
    },
    "supervision": {
        "face": "#FEF2F2",
        "edge": "#B91C1C",
    },
    "STM": {
        "face": "#F0FDFA",
        "edge": "#0F766E",
    },
    "LTM": {
        "face": "#ECFEFF",
        "edge": "#0891B2",
    },
    "critique": {
        "face": "#FEE2E2",
        "edge": "#991B1B",
    },
    "reflexe": {
        "face": "#FFFBEB",
        "edge": "#B45309",
    },
    "homeostasie": {
        "face": "#F3F4F6",
        "edge": "#111827",
    },
    "state": {
        "face": "#F8FAFC",
        "edge": "#475569",
    },
}

DEFAULT_NODE_PALETTE = {
    "face": "#F9FAFB",
    "edge": "#374151",
}

EDGE_STYLES = {
    "information": {
        "color": COLOR_EDGE_INFORMATION,
        "linestyle": "-",
        "linewidth": 1.45,
        "arrowsize": 15,
    },
    "perception": {
        "color": COLOR_EDGE_PERCEPTION,
        "linestyle": "-",
        "linewidth": 1.45,
        "arrowsize": 15,
    },
    "supervision": {
        "color": COLOR_EDGE_SUPERVISION,
        "linestyle": ":",
        "linewidth": 2.05,
        "arrowsize": 17,
    },
    "critic": {
        "color": COLOR_EDGE_CRITIC,
        "linestyle": "--",
        "linewidth": 1.45,
        "arrowsize": 15,
    },
    "reflex": {
        "color": COLOR_EDGE_REFLEX,
        "linestyle": "-.",
        "linewidth": 1.45,
        "arrowsize": 15,
    },
    "control": {
        "color": COLOR_EDGE_CONTROL,
        "linestyle": "--",
        "linewidth": 1.35,
        "arrowsize": 14,
    },
    "generation": {
        "color": COLOR_EDGE_GENERATION,
        "linestyle": "--",
        "linewidth": 1.40,
        "arrowsize": 14,
    },
    "stm": {
        "color": COLOR_EDGE_STM,
        "linestyle": "-",
        "linewidth": 1.55,
        "arrowsize": 15,
    },
    "ltm": {
        "color": COLOR_EDGE_LTM,
        "linestyle": "-",
        "linewidth": 1.55,
        "arrowsize": 15,
    },
    "action": {
        "color": COLOR_EDGE_ACTION,
        "linestyle": "-",
        "linewidth": 1.65,
        "arrowsize": 16,
    },
}

REGISTER_LEGEND_ITEMS = []  # Optional static legend items. Empty means: infer from graph registers.

REGISTER_DISPLAY_NAMES = {
    "phenomenal": "phenomenal",
    "perception": "perception",
    "memory": "memory",
    "STM": "short-term memory",
    "LTM": "long-term memory",
    "cognition": "cognition",
    "automatisme": "automatisme",
    "action": "action",
    "critique": "critique",
    "reflexe": "reflexe",
    "state": "state",
    "homeostasie": "homeostasie",
}

GRAPH_STYLE = {
    "node_palettes": NODE_PALETTES,
    "edge_styles": EDGE_STYLES,
    "register_legend_items": REGISTER_LEGEND_ITEMS,
    "register_display_names": REGISTER_DISPLAY_NAMES,
    "show_edge_labels": SHOW_EDGE_LABELS,
    "show_register_legend": SHOW_REGISTER_LEGEND,
    "show_homeostasie": SHOW_HOMEOSTASIE,
    "show_critique": SHOW_CRITIQUE,
    "font_family": FONT_FAMILY,
    "font_size_node": FONT_SIZE_NODE,
    "font_size_edge": FONT_SIZE_EDGE,
    "font_size_note": FONT_SIZE_NOTE,
    "font_size_phrase": FONT_SIZE_PHRASE,
    "font_size_legend": FONT_SIZE_LEGEND,
    "font_size_legend_title": FONT_SIZE_LEGEND_TITLE,
    "note_fontstyle": NOTE_FONTSTYLE,
    "phrase_fontstyle": PHRASE_FONTSTYLE,
    "legend_title_weight": LEGEND_TITLE_WEIGHT,
    "state_circle_radius": STATE_CIRCLE_RADIUS,
    "state_linewidth": STATE_LINEWIDTH,
    "box_pad": BOX_PAD,
    "box_radius": BOX_RADIUS,
    "box_linewidth": BOX_LINEWIDTH,
    "factor_width": FACTOR_WIDTH,
    "factor_height": FACTOR_HEIGHT,
    "factor_linewidth": FACTOR_LINEWIDTH,
    "arrow_block_gap": ARROW_BLOCK_GAP,
    "label_bbox_alpha": LABEL_BBOX_ALPHA,
    "label_bbox_pad": LABEL_BBOX_PAD,
    "node_note_offset_y": NODE_NOTE_OFFSET_Y,
    "node_note_gap": NODE_NOTE_GAP,
    "legend_x": LEGEND_X,
    "legend_y": LEGEND_Y,
    "legend_line_height": LEGEND_LINE_HEIGHT,
    "legend_box_pad": LEGEND_BOX_PAD,
    "legend_auto_position": LEGEND_AUTO_POSITION,
    "legend_x_gap": LEGEND_X_GAP,
    "color_ink": COLOR_INK,
    "color_note": COLOR_NOTE,
    "color_phrase": COLOR_PHRASE,
    "color_label_bbox": COLOR_LABEL_BBOX,
    "color_label_edge": COLOR_LABEL_EDGE,
    "color_legend_title": COLOR_LEGEND_TITLE,
    "color_background": COLOR_BACKGROUND,
    "base_figsize": BASE_FIGSIZE,
    "layout_spacing_ratio": LAYOUT_SPACING_RATIO,
    "dpi": DPI,
    "show_node_notes": SHOW_NODE_NOTES,
    "legend_width": LEGEND_WIDTH,
    "x_margin_left": X_MARGIN_LEFT,
    "x_margin_right": X_MARGIN_RIGHT,
    "y_margin_bottom": Y_MARGIN_BOTTOM,
    "y_margin_top": Y_MARGIN_TOP,
    "default_node_palette": DEFAULT_NODE_PALETTE,
}

_MATPLOTLIB = {}


def _ensure_matplotlib():
    if _MATPLOTLIB:
        return _MATPLOTLIB

    import matplotlib

    matplotlib.use("Agg")

    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyArrowPatch, PathPatch
    from matplotlib.path import Path

    plt.rcParams["font.family"] = FONT_FAMILY
    plt.rcParams["mathtext.fontset"] = "cm"

    _MATPLOTLIB.update(
        {
            "plt": plt,
            "Circle": Circle,
            "FancyArrowPatch": FancyArrowPatch,
            "PathPatch": PathPatch,
            "Path": Path,
        }
    )
    return _MATPLOTLIB


def scaled_figsize(base_figsize=BASE_FIGSIZE, layout_spacing_ratio=LAYOUT_SPACING_RATIO):
    width, height = base_figsize
    return width * layout_spacing_ratio, height * layout_spacing_ratio


def scale_positions(base_pos, layout_spacing_ratio=LAYOUT_SPACING_RATIO):
    return {
        name: (x * layout_spacing_ratio, y * layout_spacing_ratio)
        for name, (x, y) in base_pos.items()
    }


def positive_min(*values):
    positives = [value for value in values if value > 0]
    return min(positives) if positives else 0.0


def node_palette(style, register):
    return style["node_palettes"].get(register, style["default_node_palette"])


def unpack_node(node):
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


def draw_circle(ax, xy, label, register, style=GRAPH_STYLE):
    Circle = _ensure_matplotlib()["Circle"]
    x, y = xy
    palette = node_palette(style, register)
    circle = Circle(
        (x, y),
        style["state_circle_radius"],
        facecolor=palette["face"],
        edgecolor=palette["edge"],
        linewidth=style["state_linewidth"],
        zorder=3,
    )
    ax.add_patch(circle)
    ax.text(
        x,
        y,
        label,
        ha="center",
        va="center",
        fontsize=style["font_size_node"],
        family=style["font_family"],
        color=style["color_ink"],
        zorder=4,
    )
    return circle


def draw_rectangle(ax, xy, label, register, style=GRAPH_STYLE):
    x, y = xy
    palette = node_palette(style, register)
    box_style = dict(
        boxstyle=f"round,pad={style['box_pad']},rounding_size={style['box_radius']}",
        facecolor=palette["face"],
        edgecolor=palette["edge"],
        linewidth=style["box_linewidth"],
    )
    return ax.text(
        x,
        y,
        label,
        ha="center",
        va="center",
        fontsize=style["font_size_node"],
        family=style["font_family"],
        color=style["color_ink"],
        bbox=box_style,
        zorder=4,
    )


def factor_path(x, y, style=GRAPH_STYLE):
    Path = _ensure_matplotlib()["Path"]
    width = style["factor_width"]
    height = style["factor_height"]
    left = x - width / 2
    right = x + width / 2
    top = y + height / 2
    bottom = y - height / 2
    curve_mid = x + width * 0.20

    vertices = [
        (left, bottom),
        (curve_mid, bottom),
        (right, bottom),
        (right, y),
        (right, top),
        (curve_mid, top),
        (left, top),
        (left, bottom),
        (left, bottom),
    ]
    codes = [
        Path.MOVETO,
        Path.LINETO,
        Path.CURVE3,
        Path.CURVE3,
        Path.CURVE3,
        Path.CURVE3,
        Path.LINETO,
        Path.LINETO,
        Path.CLOSEPOLY,
    ]
    return Path(vertices, codes)


def draw_factor(ax, xy, label, register, style=GRAPH_STYLE):
    PathPatch = _ensure_matplotlib()["PathPatch"]
    x, y = xy
    palette = node_palette(style, register)
    body = PathPatch(
        factor_path(x, y, style),
        facecolor=palette["face"],
        edgecolor=palette["edge"],
        linewidth=style["factor_linewidth"],
        zorder=4,
    )
    ax.add_patch(body)
    text = ax.text(
        x,
        y,
        label,
        ha="center",
        va="center",
        fontsize=style["font_size_node"],
        family=style["font_family"],
        color=style["color_ink"],
        zorder=5,
    )
    return {"body": body, "text": text}


def draw_phrase(ax, xy, label, _register, style=GRAPH_STYLE):
    x, y = xy
    return ax.text(
        x,
        y,
        label,
        ha="center",
        va="center",
        fontsize=style["font_size_phrase"],
        family=style["font_family"],
        fontstyle=style["phrase_fontstyle"],
        color=style["color_phrase"],
        zorder=5,
    )


def draw_nodes(ax, nodes, pos, style=GRAPH_STYLE):
    node_artists = {}
    for name, node in nodes.items():
        parts = unpack_node(node)
        label = parts["label"]
        block_style = parts["block_style"]
        register = parts["register"]
        if block_style == "circle":
            node_artists[name] = draw_circle(ax, pos[name], label, register, style)
        elif block_style == "factor":
            node_artists[name] = draw_factor(ax, pos[name], label, register, style)
        elif block_style == "phrase":
            node_artists[name] = draw_phrase(ax, pos[name], label, register, style)
        else:
            node_artists[name] = draw_rectangle(ax, pos[name], label, register, style)
    return node_artists


def draw_note(ax, nodes, pos, node_name, note, style=GRAPH_STYLE):
    x, y = pos[node_name]
    block_style = unpack_node(nodes[node_name])["block_style"]
    if block_style == "circle":
        note_y = y - style["state_circle_radius"] - style["node_note_gap"]
    else:
        note_y = y + style["node_note_offset_y"]

    ax.text(
        x,
        note_y,
        note,
        ha="center",
        va="top",
        fontsize=style["font_size_note"],
        family=style["font_family"],
        fontstyle=style["note_fontstyle"],
        color=style["color_note"],
        zorder=6,
    )


def draw_notes(ax, nodes, pos, node_notes, style=GRAPH_STYLE):
    for name, note in node_notes.items():
        draw_note(ax, nodes, pos, name, note, style)


def legend_anchor(pos, style=GRAPH_STYLE):
    if not style["legend_auto_position"]:
        return style["legend_x"], style["legend_y"]

    xs = [x for x, _ in pos.values()]
    ys = [y for _, y in pos.values()]
    return max(xs) + style["legend_x_gap"], max(ys)


def graph_register_legend_items(nodes, style=GRAPH_STYLE):
    configured_items = style.get("register_legend_items", [])
    if configured_items:
        return configured_items

    registers = []
    seen = set()
    for node in nodes.values():
        register = unpack_node(node)["register"]
        if register and register not in seen:
            seen.add(register)
            registers.append(register)

    display_names = style.get("register_display_names", {})
    return [(register, display_names.get(register, register)) for register in registers]


def draw_register_legend(ax, pos, nodes, style=GRAPH_STYLE):
    if not style["show_register_legend"]:
        return

    legend_x, legend_y = legend_anchor(pos, style)
    legend_items = graph_register_legend_items(nodes, style)

    ax.text(
        legend_x,
        legend_y,
        "Registres",
        ha="left",
        va="top",
        fontsize=style["font_size_legend_title"],
        family=style["font_family"],
        color=style["color_legend_title"],
        weight=style["legend_title_weight"],
        zorder=7,
    )

    for index, (register, text) in enumerate(legend_items, start=1):
        palette = node_palette(style, register)
        y = legend_y - index * style["legend_line_height"]
        ax.text(
            legend_x,
            y,
            text,
            ha="left",
            va="top",
            fontsize=style["font_size_legend"],
            family=style["font_family"],
            color=style["color_ink"],
            zorder=7,
            bbox=dict(
                boxstyle=f"round,pad={style['legend_box_pad']},rounding_size={style['box_radius']}",
                facecolor=palette["face"],
                edgecolor=palette["edge"],
                linewidth=style["box_linewidth"],
            ),
        )


def edge_style(style, kind):
    return style["edge_styles"].get(kind, style["edge_styles"]["information"])


def operator_bounds_data(ax, renderer, text_artist):
    bbox = text_artist.get_bbox_patch().get_window_extent(renderer)
    bbox_data = bbox.transformed(ax.transData.inverted())
    return bbox_data.xmin, bbox_data.xmax, bbox_data.ymin, bbox_data.ymax


def text_bounds_data(ax, renderer, text_artist):
    bbox = text_artist.get_window_extent(renderer)
    bbox_data = bbox.transformed(ax.transData.inverted())
    return bbox_data.xmin, bbox_data.xmax, bbox_data.ymin, bbox_data.ymax


def factor_bounds_data(pos, node_name, style=GRAPH_STYLE):
    x, y = pos[node_name]
    width = style["factor_width"]
    height = style["factor_height"]
    return x - width / 2, x + width / 2, y - height / 2, y + height / 2


def boundary_point(
    ax,
    renderer,
    node_artists,
    nodes,
    pos,
    node_name,
    toward_name,
    arrow_gap=None,
    style=GRAPH_STYLE,
):
    x, y = pos[node_name]
    target_x, target_y = pos[toward_name]
    dx = target_x - x
    dy = target_y - y
    length = (dx**2 + dy**2) ** 0.5

    if length == 0:
        return x, y

    ux = dx / length
    uy = dy / length
    block_style = unpack_node(nodes[node_name])["block_style"]
    gap = style["arrow_block_gap"] if arrow_gap is None else arrow_gap

    if block_style == "circle":
        distance = style["state_circle_radius"] + gap
        return x + ux * distance, y + uy * distance

    if block_style == "factor":
        xmin, xmax, ymin, ymax = factor_bounds_data(pos, node_name, style)
    elif block_style == "phrase":
        xmin, xmax, ymin, ymax = text_bounds_data(ax, renderer, node_artists[node_name])
    else:
        xmin, xmax, ymin, ymax = operator_bounds_data(ax, renderer, node_artists[node_name])

    tx = float("inf")
    if ux > 0:
        tx = (xmax - x) / ux
    elif ux < 0:
        tx = (xmin - x) / ux

    ty = float("inf")
    if uy > 0:
        ty = (ymax - y) / uy
    elif uy < 0:
        ty = (ymin - y) / uy

    distance = positive_min(tx, ty) + gap
    return x + ux * distance, y + uy * distance


def draw_arrow(
    ax,
    renderer,
    node_artists,
    nodes,
    pos,
    source,
    target,
    kind,
    label,
    rad,
    label_offset,
    source_gap=None,
    target_gap=None,
    style=GRAPH_STYLE,
):
    FancyArrowPatch = _ensure_matplotlib()["FancyArrowPatch"]
    x1, y1 = pos[source]
    x2, y2 = pos[target]
    start = boundary_point(
        ax,
        renderer,
        node_artists,
        nodes,
        pos,
        source,
        target,
        source_gap,
        style,
    )
    end = boundary_point(
        ax,
        renderer,
        node_artists,
        nodes,
        pos,
        target,
        source,
        target_gap,
        style,
    )
    edge = edge_style(style, kind)

    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=edge["arrowsize"],
        linewidth=edge["linewidth"],
        linestyle=edge["linestyle"],
        color=edge["color"],
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=0,
        shrinkB=0,
        zorder=1,
    )
    ax.add_patch(arrow)

    if label and style["show_edge_labels"]:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(
            mx,
            my,
            label,
            fontsize=style["font_size_edge"],
            family=style["font_family"],
            ha="center",
            va="center",
            color=edge["color"],
            zorder=5,
            bbox=dict(
                facecolor=style["color_label_bbox"],
                edgecolor=style["color_label_edge"],
                alpha=style["label_bbox_alpha"],
                pad=style["label_bbox_pad"],
            ),
        )


def draw_edges(ax, renderer, node_artists, nodes, pos, edges, edge_draw_params, style=GRAPH_STYLE):
    for source, target, kind, label in edges:
        params = edge_draw_params.get((source, target), {})
        draw_arrow(
            ax,
            renderer,
            node_artists,
            nodes,
            pos,
            source,
            target,
            kind,
            label,
            params.get("rad", 0.0),
            params.get("label_offset", (0, 0)),
            params.get("source_gap"),
            params.get("target_gap"),
            style,
        )


def render_graph(graph, output_path=OUTPUT_PATH, style=GRAPH_STYLE):
    runtime = _ensure_matplotlib()
    plt = runtime["plt"]
    plt.rcParams["font.family"] = style["font_family"]

    nodes = graph["nodes"]
    edges = graph["edges"]
    pos = graph["positions"]
    node_notes = graph.get("node_notes", {})
    edge_draw_params = graph.get("edge_draw_params", {})

    fig, ax = plt.subplots(
        figsize=scaled_figsize(
            style["base_figsize"],
            style["layout_spacing_ratio"],
        )
    )
    ax.set_facecolor(style["color_background"])
    fig.patch.set_facecolor(style["color_background"])
    ax.set_aspect("equal", adjustable="box")

    xs = [point[0] for point in pos.values()]
    ys = [point[1] for point in pos.values()]
    legend_right = style["legend_x"] + style["legend_width"] if style["show_register_legend"] else max(xs)
    if style["show_register_legend"]:
        legend_x, _ = legend_anchor(pos, style)
        legend_right = legend_x + style["legend_width"]

    ax.set_xlim(min(xs) - style["x_margin_left"], max(max(xs), legend_right) + style["x_margin_right"])
    ax.set_ylim(min(ys) - style["y_margin_bottom"], max(ys) + style["y_margin_top"])

    node_artists = draw_nodes(ax, nodes, pos, style)

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    draw_edges(ax, renderer, node_artists, nodes, pos, edges, edge_draw_params, style)

    if style["show_node_notes"]:
        draw_notes(ax, nodes, pos, node_notes, style)

    draw_register_legend(ax, pos, nodes, style)

    ax.axis("off")
    plt.tight_layout()
    plt.savefig(
        output_path,
        dpi=style["dpi"],
        bbox_inches="tight",
        facecolor=style["color_background"],
    )
    plt.close(fig)

    return output_path


# ============================================================
# INTERACTIVE HTML/SVG RENDERING
# ============================================================

INTERACTIVE_OUTPUT_PATH = "interactive_cognitive_training_graph.html"
SVG_UNIT = 52


def _math_label(label):
    text = str(label)
    if text.startswith("$") and text.endswith("$"):
        return text
    return rf"\({text}\)"


def _measure_label(label):
    return str(label).strip("$")


def _graph_bounds(positions, style):
    xs = [point[0] for point in positions.values()]
    ys = [point[1] for point in positions.values()]
    min_x = min(xs) - style["x_margin_left"]
    max_x = max(xs) + style["x_margin_right"]
    min_y = min(ys) - style["y_margin_bottom"]
    max_y = max(ys) + style["y_margin_top"]
    return min_x, max_x, min_y, max_y


def _screen_positions(positions, style, unit):
    min_x, _max_x, _min_y, max_y = _graph_bounds(positions, style)
    return {
        name: {
            "x": (x - min_x) * unit,
            "y": (max_y - y) * unit,
        }
        for name, (x, y) in positions.items()
    }


def _canvas_size(positions, style, unit):
    min_x, max_x, min_y, max_y = _graph_bounds(positions, style)
    return {
        "width": (max_x - min_x) * unit,
        "height": (max_y - min_y) * unit,
        "minX": min_x,
        "maxY": max_y,
        "unit": unit,
    }


def _node_payload(nodes, style, unit):
    payload = {}
    for name, node in nodes.items():
        parts = unpack_node(node)
        label = parts["label"]
        register = parts["register"]
        block_style = parts["block_style"]
        palette = node_palette(style, register)
        payload[name] = {
            "name": name,
            "label": str(label),
            "labelMeasure": _measure_label(label),
            "labelMath": _math_label(label),
            "blockStyle": block_style,
            "register": register,
            "face": palette["face"],
            "edge": palette["edge"],
        }
    return payload


def _edge_payload(edges, edge_draw_params):
    payload = []
    for source, target, kind, label in edges:
        params = edge_draw_params.get((source, target), {})
        payload.append(
            {
                "source": source,
                "target": target,
                "kind": kind,
                "label": str(label),
                "labelMeasure": _measure_label(label),
                "labelMath": _math_label(label),
                "rad": params.get("rad", 0.0),
                "labelOffset": params.get("label_offset", (0, 0)),
                "sourceGap": params.get("source_gap"),
                "targetGap": params.get("target_gap"),
            }
        )
    return payload


def _base_position_payload(graph, style):
    base_positions = graph.get("base_positions")
    if base_positions:
        return {
            name: {"x": x, "y": y}
            for name, (x, y) in base_positions.items()
        }

    ratio = style["layout_spacing_ratio"] or 1.0
    return {
        name: {"x": x / ratio, "y": y / ratio}
        for name, (x, y) in graph["positions"].items()
    }


def _graph_payload(graph, style, unit):
    positions = graph["positions"]
    return {
        "nodes": _node_payload(graph["nodes"], style, unit),
        "positions": _screen_positions(positions, style, unit),
        "basePositions": _base_position_payload(graph, style),
        "edges": _edge_payload(graph["edges"], graph.get("edge_draw_params", {})),
        "nodeNotes": graph.get("node_notes", {}),
        "canvas": _canvas_size(positions, style, unit),
    }


def _json_script_data(value):
    text = json.dumps(value, ensure_ascii=False)
    return (
        text.replace("&", r"\u0026")
        .replace("<", r"\u003c")
        .replace(">", r"\u003e")
    )


def _html_document(payload, style, title):
    graph_json = _json_script_data(payload)
    style_json = _json_script_data(style)
    title_text = html.escape(title)

    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_text}</title>
  <script>
    window.MathJax = {{
      tex: {{ inlineMath: [["$", "$"], ["\\\\(", "\\\\)"]] }},
      svg: {{ fontCache: "global" }},
      options: {{ enableMenu: false }}
    }};
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
  <style>
    :root {{
      color: {style["color_ink"]};
      background: {style["color_background"]};
      font-family: {style["font_family"]}, serif;
    }}
    body {{
      margin: 0;
      background: {style["color_background"]};
      overflow: hidden;
    }}
    .toolbar {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      height: 44px;
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 0 12px;
      background: rgba(255, 255, 255, 0.94);
      border-bottom: 1px solid #E5E7EB;
      z-index: 10;
      box-sizing: border-box;
    }}
    .toolbar-title {{
      font-size: 14px;
      font-weight: 700;
      margin-right: 10px;
      white-space: nowrap;
    }}
    button {{
      height: 28px;
      padding: 0 10px;
      border: 1px solid #D1D5DB;
      border-radius: 6px;
      background: #F9FAFB;
      color: #111827;
      font: 13px system-ui, sans-serif;
      cursor: pointer;
    }}
    button:hover {{
      background: #F3F4F6;
    }}
    .toggle {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      height: 28px;
      padding: 0 8px;
      border: 1px solid #D1D5DB;
      border-radius: 6px;
      background: #FFFFFF;
      color: #111827;
      font: 13px system-ui, sans-serif;
      cursor: pointer;
      user-select: none;
      white-space: nowrap;
    }}
    .toggle input {{
      margin: 0;
      accent-color: #111827;
    }}
    #status {{
      font: 12px system-ui, sans-serif;
      color: #6B7280;
      margin-left: 8px;
    }}
    #viewport {{
      width: 100vw;
      height: 100vh;
      padding-top: 44px;
      box-sizing: border-box;
      overflow: auto;
    }}
    svg {{
      display: block;
      background: {style["color_background"]};
    }}
    .edge-path {{
      fill: none;
      pointer-events: none;
    }}
    .edge-label {{
      font-family: {style["font_family"]}, serif;
      font-size: {style["font_size_edge"]}px;
      dominant-baseline: middle;
      text-anchor: middle;
      pointer-events: none;
      paint-order: stroke;
      stroke: {style["color_label_bbox"]};
      stroke-width: 5px;
      stroke-linejoin: round;
    }}
    .node {{
      cursor: grab;
      user-select: none;
    }}
    .node.dragging {{
      cursor: grabbing;
    }}
    .node-label {{
      fill: {style["color_ink"]};
      font-family: {style["font_family"]}, serif;
      font-size: {style["font_size_node"]}px;
      dominant-baseline: middle;
      text-anchor: middle;
      pointer-events: none;
    }}
    .math-label-foreign {{
      overflow: visible;
      pointer-events: none;
    }}
    .math-label-box {{
      width: 100%;
      height: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      color: {style["color_ink"]};
      font-family: {style["font_family"]}, serif;
      line-height: 1;
      pointer-events: none;
    }}
    .math-label-box mjx-container {{
      margin: 0 !important;
    }}
    .math-label-box svg {{
      display: inline !important;
      background: transparent !important;
    }}
    .node-note {{
      fill: {style["color_note"]};
      font-family: {style["font_family"]}, serif;
      font-size: {style["font_size_note"]}px;
      font-style: {style["note_fontstyle"]};
      dominant-baseline: hanging;
      text-anchor: middle;
      pointer-events: none;
    }}
  </style>
</head>
<body>
  <div class="toolbar">
    <div class="toolbar-title">{title_text}</div>
    <button id="reset" type="button">Reset</button>
    <button id="copy" type="button">Copy positions</button>
    <label class="toggle" title="Afficher ou masquer le registre homéostasie">
      <input id="toggle-homeostasie" type="checkbox" checked>
      Homeostasie
    </label>
    <label class="toggle" title="Afficher ou masquer le registre critique">
      <input id="toggle-critic" type="checkbox" checked>
      Critic
    </label>
    <span id="status"></span>
  </div>
  <div id="viewport">
    <svg id="graph"></svg>
  </div>
  <script id="graph-data" type="application/json">{graph_json}</script>
  <script id="graph-style" type="application/json">{style_json}</script>
  <script>
const graph = JSON.parse(document.getElementById("graph-data").textContent);
const style = JSON.parse(document.getElementById("graph-style").textContent);
const svg = document.getElementById("graph");
const statusNode = document.getElementById("status");
const unit = graph.canvas.unit;
const initialPositions = JSON.parse(JSON.stringify(graph.positions));
const nodeState = new Map();
const edgeState = [];
const visibleRegisters = {{
  homeostasie: true,
  critique: true,
}};

svg.setAttribute("width", Math.max(900, graph.canvas.width));
svg.setAttribute("height", Math.max(650, graph.canvas.height));
svg.setAttribute("viewBox", `0 0 ${{graph.canvas.width}} ${{graph.canvas.height}}`);

function svgEl(tag, attrs = {{}}) {{
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  Object.entries(attrs).forEach(([key, value]) => {{
    if (value !== undefined && value !== null) el.setAttribute(key, value);
  }});
  return el;
}}

function htmlEl(tag, attrs = {{}}) {{
  const el = document.createElement(tag);
  Object.entries(attrs).forEach(([key, value]) => {{
    if (key === "class") el.className = value;
    else if (value !== undefined && value !== null) el.setAttribute(key, value);
  }});
  return el;
}}

function textWidth(text, fontSize) {{
  return Math.max(0, String(text).length * fontSize * 0.48);
}}

function mathLabelBox(metrics, node) {{
  const fontSize = node.blockStyle === "phrase" ? style.font_size_phrase : style.font_size_node;
  if (metrics.shape === "circle") {{
    return {{
      width: Math.max(metrics.r * 2.15, textWidth(node.labelMeasure, fontSize) + 14),
      height: metrics.r * 1.35,
      fontSize,
    }};
  }}
  if (metrics.shape === "factor" || metrics.shape === "rect") {{
    return {{
      width: metrics.width,
      height: metrics.height,
      fontSize,
    }};
  }}
  return {{
    width: metrics.width,
    height: metrics.height,
    fontSize,
  }};
}}

function makeMathLabel(latex, box, className = "math-label-box") {{
  const foreignObject = svgEl("foreignObject", {{
    class: "math-label-foreign",
    x: -box.width / 2,
    y: -box.height / 2,
    width: box.width,
    height: box.height,
  }});
  const label = htmlEl("div", {{ class: className }});
  label.style.fontSize = `${{box.fontSize}}px`;
  label.textContent = latex;
  foreignObject.appendChild(label);
  return foreignObject;
}}

function nodeMetrics(node) {{
  const fontSize = style.font_size_node;
  if (node.blockStyle === "circle") {{
    return {{ shape: "circle", r: style.state_circle_radius * unit }};
  }}
  if (node.blockStyle === "factor") {{
    return {{
      shape: "factor",
      width: style.factor_width * unit,
      height: style.factor_height * unit,
    }};
  }}
  if (node.blockStyle === "phrase") {{
    return {{
      shape: "phrase",
      width: Math.max(textWidth(node.labelMeasure, style.font_size_phrase), 20),
      height: style.font_size_phrase * 1.6,
    }};
  }}
  return {{
    shape: "rect",
    width: Math.max(textWidth(node.labelMeasure, fontSize) + style.box_pad * unit * 2, 2.0 * unit),
    height: Math.max(fontSize * 2.0, 0.92 * unit),
  }};
}}

function factorPath(width, height) {{
  const left = -width / 2;
  const right = width / 2;
  const top = -height / 2;
  const bottom = height / 2;
  const mid = left + width * 0.70;
  return [
    `M ${{left}} ${{bottom}}`,
    `L ${{mid}} ${{bottom}}`,
    `Q ${{right}} ${{bottom}} ${{right}} 0`,
    `Q ${{right}} ${{top}} ${{mid}} ${{top}}`,
    `L ${{left}} ${{top}}`,
    "Z",
  ].join(" ");
}}

function linestyle(styleName) {{
  if (styleName === "--") return "8 6";
  if (styleName === ":") return "2 5";
  if (styleName === "-.") return "8 5 2 5";
  return "";
}}

function markerId(kind) {{
  return `arrow-${{kind}}`;
}}

function createMarkers(defs) {{
  Object.entries(style.edge_styles).forEach(([kind, edge]) => {{
    const marker = svgEl("marker", {{
      id: markerId(kind),
      viewBox: "0 0 10 10",
      refX: 9,
      refY: 5,
      markerWidth: Math.max(5, edge.arrowsize * 0.52),
      markerHeight: Math.max(5, edge.arrowsize * 0.52),
      orient: "auto-start-reverse",
    }});
    marker.appendChild(svgEl("path", {{ d: "M 0 0 L 10 5 L 0 10 z", fill: edge.color }}));
    defs.appendChild(marker);
  }});
}}

function setNodeTransform(node) {{
  node.group.setAttribute("transform", `translate(${{node.x}} ${{node.y}})`);
}}

function makeNode(name, node, position, nodeLayer) {{
  const metrics = nodeMetrics(node);
  const group = svgEl("g", {{ class: "node", "data-node": name }});
  group.appendChild(svgEl("title"));
  group.querySelector("title").textContent = `${{name}} | ${{node.label}}`;

  if (metrics.shape === "circle") {{
    group.appendChild(svgEl("circle", {{
      r: metrics.r,
      fill: node.face,
      stroke: node.edge,
      "stroke-width": style.state_linewidth,
    }}));
  }} else if (metrics.shape === "factor") {{
    group.appendChild(svgEl("path", {{
      d: factorPath(metrics.width, metrics.height),
      fill: node.face,
      stroke: node.edge,
      "stroke-width": style.factor_linewidth,
    }}));
  }} else if (metrics.shape !== "phrase") {{
    group.appendChild(svgEl("rect", {{
      x: -metrics.width / 2,
      y: -metrics.height / 2,
      width: metrics.width,
      height: metrics.height,
      rx: style.box_radius * unit,
      ry: style.box_radius * unit,
      fill: node.face,
      stroke: node.edge,
      "stroke-width": style.box_linewidth,
    }}));
  }}

  const labelBox = mathLabelBox(metrics, node);
  const label = makeMathLabel(node.labelMath, labelBox);
  if (metrics.shape === "phrase") {{
    label.firstChild.style.fontStyle = style.phrase_fontstyle;
    label.firstChild.style.color = style.color_phrase;
  }}
  group.appendChild(label);

  if (style.show_node_notes && graph.nodeNotes[name]) {{
    const note = svgEl("text", {{ class: "node-note" }});
    let noteY = style.node_note_offset_y * -unit;
    if (metrics.shape === "circle") {{
      noteY = metrics.r + style.node_note_gap * unit;
    }} else if (metrics.shape === "factor") {{
      noteY = metrics.height / 2 + style.node_note_gap * unit;
    }} else if (metrics.shape === "rect") {{
      noteY = metrics.height / 2 + style.node_note_gap * unit;
    }}
    note.setAttribute("y", noteY);
    note.textContent = graph.nodeNotes[name];
    group.appendChild(note);
  }}

  const state = {{
    name,
    group,
    metrics,
    x: position.x,
    y: position.y,
  }};
  setNodeTransform(state);
  nodeLayer.appendChild(group);
  nodeState.set(name, state);
  enableDrag(state);
}}

function boundaryPoint(node, target, gap) {{
  const dx = target.x - node.x;
  const dy = target.y - node.y;
  const length = Math.hypot(dx, dy) || 1;
  const ux = dx / length;
  const uy = dy / length;
  const extra = (gap ?? style.arrow_block_gap) * unit;
  const m = node.metrics;

  if (m.shape === "circle") {{
    return {{ x: node.x + ux * (m.r + extra), y: node.y + uy * (m.r + extra) }};
  }}

  const halfW = (m.width || 0) / 2;
  const halfH = (m.height || 0) / 2;
  const tx = ux === 0 ? Infinity : halfW / Math.abs(ux);
  const ty = uy === 0 ? Infinity : halfH / Math.abs(uy);
  const distance = Math.min(tx, ty) + extra;
  return {{ x: node.x + ux * distance, y: node.y + uy * distance }};
}}

function edgePath(source, target, rad, sourceGap, targetGap) {{
  const start = boundaryPoint(source, target, sourceGap);
  const end = boundaryPoint(target, source, targetGap);
  const dx = end.x - start.x;
  const dy = end.y - start.y;
  const length = Math.hypot(dx, dy) || 1;
  if (!rad) return {{ d: `M ${{start.x}} ${{start.y}} L ${{end.x}} ${{end.y}}`, mid: {{ x: (start.x + end.x) / 2, y: (start.y + end.y) / 2 }} }};
  const mx = (start.x + end.x) / 2;
  const my = (start.y + end.y) / 2;
  const cx = mx + (-dy / length) * rad * length;
  const cy = my + (dx / length) * rad * length;
  return {{ d: `M ${{start.x}} ${{start.y}} Q ${{cx}} ${{cy}} ${{end.x}} ${{end.y}}`, mid: {{ x: cx, y: cy }} }};
}}

function makeEdges(edgeLayer, labelLayer) {{
  graph.edges.forEach((edge) => {{
    const edgeStyle = style.edge_styles[edge.kind] || style.edge_styles.information;
    const markerKind = style.edge_styles[edge.kind] ? edge.kind : "information";
    const path = svgEl("path", {{
      class: "edge-path",
      stroke: edgeStyle.color,
      "stroke-width": edgeStyle.linewidth,
      "stroke-dasharray": linestyle(edgeStyle.linestyle),
      "marker-end": `url(#${{markerId(markerKind)}})`,
    }});
    edgeLayer.appendChild(path);

    let label = null;
    let labelBox = null;
    if (style.show_edge_labels && edge.labelMeasure) {{
      labelBox = {{
        width: Math.max(textWidth(edge.labelMeasure, style.font_size_edge) + 22, 54),
        height: style.font_size_edge * 2.2,
        fontSize: style.font_size_edge,
      }};
      label = makeMathLabel(edge.labelMath, labelBox);
      label.firstChild.style.color = edgeStyle.color;
      labelLayer.appendChild(label);
    }}

    edgeState.push({{ edge, path, label, labelBox }});
  }});
}}

function updateEdges() {{
  edgeState.forEach((item) => {{
    const source = nodeState.get(item.edge.source);
    const target = nodeState.get(item.edge.target);
    if (!source || !target) return;
    const geometry = edgePath(source, target, item.edge.rad, item.edge.sourceGap, item.edge.targetGap);
    item.path.setAttribute("d", geometry.d);
    if (item.label) {{
      const offset = item.edge.labelOffset || [0, 0];
      item.label.setAttribute("x", geometry.mid.x + offset[0] * unit - item.labelBox.width / 2);
      item.label.setAttribute("y", geometry.mid.y - offset[1] * unit - item.labelBox.height / 2);
    }}
  }});
}}

function isRegisterVisible(register) {{
  if (register === "homeostasie") return visibleRegisters.homeostasie;
  if (register === "critique") return visibleRegisters.critique;
  return true;
}}

function isEdgeVisible(edge) {{
  const sourceNode = graph.nodes[edge.source];
  const targetNode = graph.nodes[edge.target];
  if (edge.kind === "control" && !visibleRegisters.homeostasie) return false;
  if (edge.kind === "critic" && !visibleRegisters.critique) return false;
  return (
    (!sourceNode || isRegisterVisible(sourceNode.register)) &&
    (!targetNode || isRegisterVisible(targetNode.register))
  );
}}

function applyVisibility() {{
  nodeState.forEach((node, name) => {{
    const nodeDef = graph.nodes[name];
    node.group.style.display = isRegisterVisible(nodeDef.register) ? "" : "none";
  }});
  edgeState.forEach((item) => {{
    const display = isEdgeVisible(item.edge) ? "" : "none";
    item.path.style.display = display;
    if (item.label) item.label.style.display = display;
  }});
}}

function svgPoint(event) {{
  const point = new DOMPoint(event.clientX, event.clientY);
  return point.matrixTransform(svg.getScreenCTM().inverse());
}}

let active = null;

function enableDrag(node) {{
  node.group.addEventListener("pointerdown", (event) => {{
    event.preventDefault();
    const p = svgPoint(event);
    active = {{ node, dx: node.x - p.x, dy: node.y - p.y }};
    node.group.classList.add("dragging");
    node.group.setPointerCapture(event.pointerId);
  }});
}}

svg.addEventListener("pointermove", (event) => {{
  if (!active) return;
  const p = svgPoint(event);
  active.node.x = p.x + active.dx;
  active.node.y = p.y + active.dy;
  setNodeTransform(active.node);
  updateEdges();
}});

svg.addEventListener("pointerup", () => {{
  if (!active) return;
  active.node.group.classList.remove("dragging");
  active = null;
}});

svg.addEventListener("pointercancel", () => {{
  if (!active) return;
  active.node.group.classList.remove("dragging");
  active = null;
}});

function exportPositions() {{
  const positions = {{}};
  nodeState.forEach((node, name) => {{
    const x = node.x / unit + graph.canvas.minX;
    const y = graph.canvas.maxY - node.y / unit;
    const ratio = style.layout_spacing_ratio || 1;
    positions[name] = [Number((x / ratio).toFixed(3)), Number((y / ratio).toFixed(3))];
  }});
  return positions;
}}

function currentBasePosition(name) {{
  const node = nodeState.get(name);
  if (node) {{
    const ratio = style.layout_spacing_ratio || 1;
    const scaledX = node.x / unit + graph.canvas.minX;
    const scaledY = graph.canvas.maxY - node.y / unit;
    return {{ x: scaledX / ratio, y: scaledY / ratio }};
  }}
  const fallback = graph.basePositions ? graph.basePositions[name] : null;
  if (!fallback) return null;
  return {{ x: fallback.x, y: fallback.y }};
}}

function formatPythonNumber(value) {{
  const rounded = Number(value.toFixed(3));
  const clean = Object.is(rounded, -0) ? 0 : rounded;
  if (Number.isInteger(clean)) return clean.toFixed(1);
  return clean.toFixed(3).replace(/0+$/, "").replace(/\\.$/, "");
}}

function formatBasePosBlock() {{
  const entries = Object.keys(graph.basePositions || graph.positions)
    .map((name) => [name, currentBasePosition(name)])
    .filter((entry) => entry[1]);
  const lines = ["    base_pos = {{"];

  entries.forEach(([name, position]) => {{
    lines.push(
      `        "${{name}}": (${{formatPythonNumber(position.x)}}, ${{formatPythonNumber(position.y)}}),`
    );
  }});

  lines.push("    }}");
  return lines.join("\\n");
}}

async function copyText(text) {{
  try {{
    await navigator.clipboard.writeText(text);
    return true;
  }} catch (_error) {{
    const textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.left = "-9999px";
    document.body.appendChild(textarea);
    textarea.focus();
    textarea.select();
    textarea.setSelectionRange(0, textarea.value.length);
    let copied = false;
    try {{
      copied = document.execCommand("copy");
    }} finally {{
      document.body.removeChild(textarea);
    }}
    return copied;
  }}
}}

function focusInitialView() {{
  const viewport = document.getElementById("viewport");
  const nodes = Array.from(nodeState.values());
  if (!nodes.length) return;
  const topLimit = Math.min(...nodes.map((node) => node.y)) + 260;
  const topNodes = nodes.filter((node) => node.y <= topLimit);
  const focusNodes = topNodes.length ? topNodes : nodes;
  const minX = Math.min(...focusNodes.map((node) => node.x));
  const minY = Math.min(...focusNodes.map((node) => node.y));
  viewport.scrollLeft = Math.max(0, minX - 140);
  viewport.scrollTop = Math.max(0, minY - 90);
}}

document.getElementById("reset").addEventListener("click", () => {{
  nodeState.forEach((node, name) => {{
    node.x = initialPositions[name].x;
    node.y = initialPositions[name].y;
    setNodeTransform(node);
  }});
  updateEdges();
  statusNode.textContent = "";
}});

document.getElementById("copy").addEventListener("click", async () => {{
  const text = formatBasePosBlock();
  const copied = await copyText(text);
  statusNode.textContent = copied
    ? "base_pos copied"
    : "copy blocked by browser";
}});

document.getElementById("toggle-homeostasie").addEventListener("change", (event) => {{
  visibleRegisters.homeostasie = event.target.checked;
  applyVisibility();
}});

document.getElementById("toggle-critic").addEventListener("change", (event) => {{
  visibleRegisters.critique = event.target.checked;
  applyVisibility();
}});

function typesetMathLabels() {{
  if (window.MathJax && window.MathJax.typesetPromise) {{
    window.MathJax.typesetPromise([svg]).catch((error) => {{
      console.warn("MathJax rendering failed", error);
    }});
  }}
}}

const defs = svgEl("defs");
createMarkers(defs);
svg.appendChild(defs);
const edgeLayer = svgEl("g", {{ id: "edges" }});
const labelLayer = svgEl("g", {{ id: "edge-labels" }});
const nodeLayer = svgEl("g", {{ id: "nodes" }});
svg.appendChild(edgeLayer);
svg.appendChild(labelLayer);
svg.appendChild(nodeLayer);

makeEdges(edgeLayer, labelLayer);
Object.entries(graph.nodes).forEach(([name, node]) => makeNode(name, node, graph.positions[name], nodeLayer));
updateEdges();
applyVisibility();
focusInitialView();
window.addEventListener("load", typesetMathLabels);
  </script>
</body>
</html>
"""


def render_interactive_graph(
    graph,
    output_path=INTERACTIVE_OUTPUT_PATH,
    style=GRAPH_STYLE,
    title="Interactive cognitive graph",
    unit=SVG_UNIT,
):
    """Generate an interactive HTML/SVG graph with draggable nodes."""

    payload = _graph_payload(graph, style, unit)
    html_text = _html_document(payload, style, title)
    path = Path(output_path)
    path.write_text(html_text, encoding="utf-8")
    return str(path)
