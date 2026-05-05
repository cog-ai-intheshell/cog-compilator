"""Animate Mealy-like tokens on the exact homeostatic cognitive graph."""

from __future__ import annotations

import importlib.util
import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
DEFAULT_SOURCE_GRAPH_PATH = SCRIPT_DIR / "main-v3.py"
OUTPUT_PATH = PROJECT_DIR / "mealy_homeostasie.html"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from graph_library import GRAPH_STYLE, SVG_UNIT, _graph_payload, _html_document  # noqa: E402
from lib_analyse_cognitive import filter_graph_display  # noqa: E402


# These routes use nodes and edges from the selected source graph.
# The graph itself is not redefined here: tokens are overlaid on the exact graph.
DATASET_ROUTE = [
    "eta_strategy",
    "f_dataset",
    "DatasetCreation",
    "gamma_dataset",
    "Append_M_y",
    "M_dataset",
    "Read_M_y",
    "eta_bar_dataset",
    "Per_Dataset",
    "alpha_dataset",
]

LEARN_ROUTE = [
    "eta_market",
    "DataGathering",
    "alpha_X",
    "Preprocess_Cog",
    "gamma_preprocess",
    "Append_M_preprocess",
    "M_preprocess",
    "Read_M_preprocess",
    "eta_bar_preprocess",
    "Per_Preprocess",
    "alpha_prepared",
    "Norm_Cog",
    "gamma_norm",
    "Append_M_norm",
    "M_norm",
    "Read_M_norm",
    "eta_bar_norm",
    "Per_Norm",
    "alpha_X_context",
]

COGNITIVE_PARALLEL_ROUTES = [
    {
        "name": "cpd",
        "suffix": "C",
        "route": [
            "alpha_X_context",
            "CPD",
            "beta_CPD",
        ],
    },
    {
        "name": "vsn",
        "suffix": "V",
        "route": [
            "alpha_X_context",
            "VSN",
            "beta_VSN",
        ],
    },
    {
        "name": "encoder",
        "suffix": "E",
        "route": [
            "alpha_X_context",
            "Enc_Cog",
            "beta_enc",
        ],
    },
    {
        "name": "world",
        "suffix": "W",
        "route": [
            "alpha_X_context",
            "Enc_Cog",
            "beta_enc",
            "Dec_Gen",
            "eta_dec",
            "Critic_world",
            "m_wm",
            "m",
            "ScoreBase",
            "z_H_R",
            "ScoreOp",
            "s_H_R",
            "H",
        ],
    },
    {
        "name": "timefm",
        "suffix": "F",
        "route": [
            "eta_strategy",
            "f_dataset",
            "DatasetCreation",
            "gamma_dataset",
            "Append_M_y",
            "M_dataset",
            "Read_M_y",
            "eta_bar_dataset",
            "Per_Dataset",
            "alpha_Y_context",
            "TimeFM",
            "beta_FM",
        ],
    },
    {
        "name": "multitimefm",
        "suffix": "MF",
        "route": [
            "alpha_X_context",
            "MultiTimeFM",
            "beta_MFM",
        ],
    },
    {
        "name": "regime_memory",
        "suffix": "M",
        "route": [
            "alpha_X_context",
            "RegimeEncoder",
            "beta_regime",
            "Gen_Regime",
            "eta_regime",
            "LTM_append",
            "M_reg_LTM_filled",
            "LTM_read",
            "eta_bar_LTM",
            "Per_LTM",
            "alpha_LTM",
            "Memory_Cog",
            "beta_memory",
            "CrossAttention",
            "beta_sim",
        ],
    },
    {
        "name": "cluster_pi",
        "suffix": "PI",
        "route": [
            "alpha_X_context",
            "RegimeEncoder",
            "beta_regime",
            "Gen_Regime",
            "eta_regime",
            "LTM_append",
            "M_reg_LTM_filled",
            "LTM_read",
            "eta_bar_LTM",
            "Per_LTM",
            "alpha_LTM",
            "Clustering_Pi",
            "beta_cluster",
            "Gen_Cluster",
            "eta_cluster",
            "Union_Learned",
            "eta_bar_learned",
            "Learned_append",
            "M_reg_learned_filled",
            "Learned_read",
            "eta_bar_learned_memory",
            "Per_Learned",
            "alpha_learned",
            "Similarity_R",
        ],
    },
    {
        "name": "similarity_regime",
        "suffix": "SR",
        "route": [
            "alpha_X_context",
            "RegimeEncoder",
            "beta_regime",
            "Gen_Regime",
            "eta_regime",
            "Union_STM",
            "eta_bar_regime",
            "STM_append",
            "M_reg_STM_filled",
            "STM_read",
            "eta_bar_STM",
            "Per_STM",
            "alpha_STM",
            "Similarity_R",
        ],
    },
]

SIMILARITY_OUTPUT_ROUTE = [
    "Similarity_R",
    "gamma_cluster",
]

XGB_INPUT_ROUTES = [
    {
        "input": "alpha_X_context",
        "name": "xgb_alpha",
        "suffix": "XA",
        "route": ["alpha_X_context", "XGB"],
    },
    {
        "input": "beta_FM",
        "name": "xgb_fm",
        "suffix": "XF",
        "route": ["beta_FM", "XGB"],
    },
    {
        "input": "beta_MFM",
        "name": "xgb_mfm",
        "suffix": "XM",
        "route": ["beta_MFM", "XGB"],
    },
    {
        "input": "beta_CPD",
        "name": "xgb_cpd",
        "suffix": "XC",
        "route": ["beta_CPD", "XGB"],
    },
    {
        "input": "beta_VSN",
        "name": "xgb_vsn",
        "suffix": "XV",
        "route": ["beta_VSN", "XGB"],
    },
    {
        "input": "beta_enc",
        "name": "xgb_enc",
        "suffix": "XE",
        "route": ["beta_enc", "XGB"],
    },
    {
        "input": "beta_sim",
        "name": "xgb_sim",
        "suffix": "XS",
        "route": ["beta_sim", "XGB"],
    },
    {
        "input": "gamma_cluster",
        "name": "xgb_cluster",
        "suffix": "XG",
        "route": ["gamma_cluster", "XGB"],
    },
]

XGB_DECISION_ROUTE = [
    "XGB",
    "beta_proba",
    "Threshold",
    "y_pred",
    "Critic_action",
    "m_gamma",
    "m",
    "ScoreBase",
    "z_H_R",
    "ScoreOp",
    "s_H_R",
    "H",
]

LEARNED_READY_NODES = [
    "DatasetCreation",
    "Preprocess_Cog",
    "Norm_Cog",
    "TimeFM",
    "CPD",
    "VSN",
    "Enc_Cog",
    "Dec_Gen",
    "Dec_Gen_Sim",
    "RegimeEncoder",
    "Gen_Regime",
    "Clustering_Pi",
    "Similarity_R",
    "Gen_Cluster",
    "Memory_Cog",
    "CrossAttention",
    "XGB",
    "Threshold",
    "ThresholdClustering",
    "ThresholdBruteforce",
]

LEGACY_LINEAR_LEARN_ROUTE = [
    *LEARN_ROUTE,
    "RegimeEncoder",
    "beta_regime",
    "Gen_Regime",
    "eta_regime",
    "Union_STM",
    "eta_bar_regime",
    "STM_append",
    "M_reg_STM_filled",
    "STM_read",
    "eta_bar_STM",
    "Per_STM",
    "alpha_STM",
    "Similarity_R",
    "gamma_cluster",
]

LIVE_ROUTE = [
    *LEARN_ROUTE,
    "RegimeEncoder",
    "beta_regime",
    "Gen_Regime",
    "eta_regime",
    "Union_STM",
    "eta_bar_regime",
    "STM_append",
    "M_reg_STM_filled",
    "STM_read",
    "eta_bar_STM",
    "Per_STM",
    "alpha_STM",
    "Similarity_R",
    "gamma_cluster",
]

HOMEO_UPDATE_ROUTE = [
    "H",
    "vartheta_model",
    "RegimeEncoder",
    "beta_regime",
    "Gen_Regime",
    "eta_regime",
]


def _resolve_source_graph_path(source_graph_path: Path | str) -> Path:
    path = Path(source_graph_path)
    if path.is_absolute():
        return path
    if path.exists():
        return path.resolve()
    return (SCRIPT_DIR / path).resolve()


def _load_source_graph_builder(source_graph_path: Path | str = DEFAULT_SOURCE_GRAPH_PATH):
    source_graph_path = _resolve_source_graph_path(source_graph_path)
    module_name = f"mealy_source_{source_graph_path.stem.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(module_name, source_graph_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load graph source: {source_graph_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_graph


def build_exact_graph(source_graph_path: Path | str = DEFAULT_SOURCE_GRAPH_PATH):
    """Return the same graph rendered by the selected source graph file."""
    build_graph = _load_source_graph_builder(source_graph_path)
    return filter_graph_display(build_graph())


def _json_data(value) -> str:
    text = json.dumps(value, ensure_ascii=False)
    return text.replace("&", r"\u0026").replace("<", r"\u003c").replace(">", r"\u003e")


def _mealy_config() -> dict:
    return {
        "datasetRoute": DATASET_ROUTE,
        "learnRoute": LEARN_ROUTE,
        "cognitiveRoutes": COGNITIVE_PARALLEL_ROUTES,
        "similarityOutputRoute": SIMILARITY_OUTPUT_ROUTE,
        "xgbInputRoutes": XGB_INPUT_ROUTES,
        "xgbDecisionRoute": XGB_DECISION_ROUTE,
        "liveRoute": LIVE_ROUTE,
        "homeoUpdateRoute": HOMEO_UPDATE_ROUTE,
        "learnedReadyNodes": LEARNED_READY_NODES,
        "defaultReadyThreshold": 36,
        "homeostasisThreshold": 0.72,
    }


def _inject_mealy_overlay(html_text: str, config: dict) -> str:
    controls = """
    <button id="mealy-toggle" type="button">Start tokens</button>
    <button id="mealy-step" type="button">Step token</button>
    <button id="mealy-stress" type="button">H +</button>
    <button id="mealy-reset" type="button">Reset tokens</button>
    <label class="toggle mealy-threshold" title="Nombre d'observations necessaires avant le mode live">
      N_ready
      <input id="mealy-threshold" type="range" min="8" max="120" value="36" step="1">
    </label>
    <span id="mealy-status">n=0/36 | learn | H=0.18</span>
"""

    styles = """
    #mealy-status {
      font: 12px system-ui, sans-serif;
      color: #374151;
      margin-left: 4px;
      white-space: nowrap;
    }
    .mealy-threshold {
      gap: 8px;
    }
    .mealy-threshold input {
      width: 92px;
      accent-color: #111827;
    }
    .mealy-token circle {
      fill: #111827;
      stroke: #FFFFFF;
      stroke-width: 2.2px;
    }
    .mealy-token.dataset circle {
      fill: #C2410C;
    }
    .mealy-token.prep circle {
      fill: #047857;
    }
    .mealy-token.cpd circle,
    .mealy-token.vsn circle,
    .mealy-token.encoder circle,
    .mealy-token.timefm circle,
    .mealy-token.multitimefm circle {
      fill: #4338CA;
    }
    .mealy-token.world circle {
      fill: #7C3AED;
    }
    .mealy-token.regime_memory circle,
    .mealy-token.cluster_pi circle,
    .mealy-token.similarity_regime circle,
    .mealy-token.similarity_output circle {
      fill: #0F766E;
    }
    .mealy-token.decision_score circle {
      fill: #92400E;
    }
    .mealy-token.xgb_alpha circle,
    .mealy-token.xgb_fm circle,
    .mealy-token.xgb_mfm circle,
    .mealy-token.xgb_cpd circle,
    .mealy-token.xgb_vsn circle,
    .mealy-token.xgb_enc circle,
    .mealy-token.xgb_sim circle,
    .mealy-token.xgb_cluster circle {
      fill: #111827;
    }
    .mealy-token.xgb_decision circle {
      fill: #92400E;
    }
    .mealy-token.homeo circle {
      fill: #991B1B;
    }
    .mealy-token text {
      fill: #111827;
      font: 700 10px system-ui, sans-serif;
      dominant-baseline: central;
      paint-order: stroke;
      stroke: #FFFFFF;
      stroke-width: 3px;
    }
    .edge-path.mealy-active {
      stroke-width: 4px;
      filter: drop-shadow(0 0 5px rgba(17, 24, 39, 0.28));
    }
    .node.mealy-learned > circle,
    .node.mealy-learned > rect,
    .node.mealy-learned > path {
      fill: #111827 !important;
      stroke: #111827 !important;
    }
    .node.mealy-learned .math-label-box {
      color: #FFFFFF !important;
    }
    .node.mealy-learned .node-note {
      fill: #111827;
      font-weight: 700;
    }
"""

    script = f"""
  <script id="mealy-config" type="application/json">{_json_data(config)}</script>
  <script>
(() => {{
  const mealyConfig = JSON.parse(document.getElementById("mealy-config").textContent);
  const tokenLayer = svgEl("g", {{ id: "mealy-token-layer" }});
  svg.appendChild(tokenLayer);

  const edgeMap = new Map();
  edgeState.forEach((item) => {{
    edgeMap.set(`${{item.edge.source}}->${{item.edge.target}}`, item);
  }});

  const sim = {{
    running: false,
    observations: 0,
    readyThreshold: mealyConfig.defaultReadyThreshold,
    homeostasisThreshold: mealyConfig.homeostasisThreshold,
    homeostasis: 0.18,
    forceUpdate: false,
    updates: 0,
    tokenId: 0,
    packets: new Map(),
    tokens: [],
    lastFrame: 0,
    spawnTimer: 0,
  }};
  const learnedNodes = new Set();
  let readyPainted = false;

  function segmentsFor(route) {{
    const segments = [];
    const missing = [];
    for (let i = 0; i < route.length - 1; i += 1) {{
      const source = route[i];
      const target = route[i + 1];
      const item = edgeMap.get(`${{source}}->${{target}}`);
      if (item) segments.push(item);
      else missing.push(`${{source}} -> ${{target}}`);
    }}
    if (missing.length) {{
      console.warn("Missing Mealy route edges", missing);
    }}
    return segments;
  }}

  const routes = {{
    dataset: segmentsFor(mealyConfig.datasetRoute),
    prep: segmentsFor(mealyConfig.learnRoute),
    live: segmentsFor(mealyConfig.liveRoute),
    homeo: segmentsFor(mealyConfig.homeoUpdateRoute),
    similarity_output: segmentsFor(mealyConfig.similarityOutputRoute),
    xgb_decision: segmentsFor(mealyConfig.xgbDecisionRoute),
  }};
  mealyConfig.cognitiveRoutes.forEach((routeConfig) => {{
    routes[routeConfig.name] = segmentsFor(routeConfig.route);
  }});
  mealyConfig.xgbInputRoutes.forEach((routeConfig) => {{
    routes[routeConfig.name] = segmentsFor(routeConfig.route);
  }});

  const cognitiveOutputByRoute = new Map([
    ["cpd", "beta_CPD"],
    ["vsn", "beta_VSN"],
    ["encoder", "beta_enc"],
    ["timefm", "beta_FM"],
    ["multitimefm", "beta_MFM"],
    ["regime_memory", "beta_sim"],
  ]);
  const xgbInputByValue = new Map(
    mealyConfig.xgbInputRoutes.map((routeConfig) => [routeConfig.input, routeConfig])
  );
  const xgbInputRouteNames = new Set(
    mealyConfig.xgbInputRoutes.map((routeConfig) => routeConfig.name)
  );

  function isReady() {{
    return sim.observations >= sim.readyThreshold;
  }}

  function setReadyLearnedState(active) {{
    if (active === readyPainted) return;
    readyPainted = active;

    if (active) {{
      mealyConfig.learnedReadyNodes.forEach((name) => {{
        const node = nodeState.get(name);
        if (!node || learnedNodes.has(name)) return;
        learnedNodes.add(name);
        node.group.classList.add("mealy-learned");
      }});
      return;
    }}

    learnedNodes.forEach((name) => {{
      const node = nodeState.get(name);
      if (node) node.group.classList.remove("mealy-learned");
    }});
    learnedNodes.clear();
  }}

  function modeLabel() {{
    if (!isReady()) return "learn";
    if (sim.homeostasis > sim.homeostasisThreshold || sim.forceUpdate) return "homeo-update";
    return "live";
  }}

  function updateMealyStatus() {{
    const status = document.getElementById("mealy-status");
    if (!status) return;
    setReadyLearnedState(isReady());
    const parallel = isReady()
      ? "alpha_X/Y ctx fork -> XGB barrier"
      : "dataset + alpha_X/Y ctx fork -> XGB barrier";
    const blocked = Array.from(sim.packets.values()).filter((packet) => {{
      return !packet.xgbDecisionStarted && packet.received.size > 0;
    }}).length;
    status.textContent = `n=${{sim.observations}}/${{sim.readyThreshold}} | ${{modeLabel()}} | ${{parallel}} | waiting XGB=${{blocked}} | H=${{sim.homeostasis.toFixed(2)}} | updates=${{sim.updates}}`;
  }}

  function setRoute(token, routeName) {{
    token.routeName = routeName;
    token.segments = routes[routeName];
    token.index = 0;
    token.progress = 0;
    token.current = token.segments[0] || null;
    token.done = !token.current;
    token.group.setAttribute("class", `mealy-token ${{routeName}}`);
  }}

  function makeBranchToken(packetId, routeName, suffix) {{
    const token = {{
      id: packetId,
      done: false,
      routeName: null,
      segments: [],
      index: 0,
      progress: 0,
      duration: 880,
      current: null,
      group: svgEl("g", {{ class: "mealy-token" }}),
    }};
    token.group.appendChild(svgEl("circle", {{ r: 7.5 }}));
    const label = svgEl("text", {{ x: 11, y: 0 }});
    label.textContent = `${{packetId}}${{suffix}}`;
    token.group.appendChild(label);
    tokenLayer.appendChild(token.group);
    setRoute(token, routeName);
    sim.tokens.push(token);
  }}

  function makeToken() {{
    const packetId = ++sim.tokenId;
    const shouldRunLive = isReady();
    sim.observations += 1;
    sim.packets.set(packetId, {{
      received: new Set(),
      xgbStarted: false,
      xgbArrivals: new Set(),
      expectedXgbInputs: [],
      xgbDecisionStarted: false,
      similarityOutputStarted: false,
    }});
    if (shouldRunLive) {{
      makeBranchToken(packetId, "prep", "P");
    }} else {{
      makeBranchToken(packetId, "dataset", "D");
      makeBranchToken(packetId, "prep", "P");
    }}
    updateMealyStatus();
  }}

  function activateEdge(item) {{
    item.path.classList.add("mealy-active");
    window.setTimeout(() => item.path.classList.remove("mealy-active"), 360);
  }}

  function enterHomeostaticLearning() {{
    sim.observations = 0;
    setReadyLearnedState(false);
    updateMealyStatus();
  }}

  function spawnCognitiveBranches(packetId) {{
    mealyConfig.cognitiveRoutes.forEach((routeConfig) => {{
      makeBranchToken(packetId, routeConfig.name, routeConfig.suffix);
    }});
  }}

  function xgbRequiredInputs(packet) {{
    return [
      "alpha_X_context",
      "beta_FM",
      "beta_MFM",
      "beta_CPD",
      "beta_VSN",
      "beta_enc",
      "beta_sim",
      "gamma_cluster",
    ];
  }}

  function tryStartSimilarityAssign(packetId) {{
    const packet = sim.packets.get(packetId);
    if (!packet || packet.similarityOutputStarted || packet.received.has("gamma_cluster")) return;
    if (!packet.received.has("cluster_context") || !packet.received.has("similarity_R")) return;

    packet.similarityOutputStarted = true;
    makeBranchToken(packetId, "similarity_output", "G");
    updateMealyStatus();
  }}

  function markInputReady(packetId, inputName) {{
    const packet = sim.packets.get(packetId);
    if (!packet) return;
    packet.received.add(inputName);
    tryStartXgbJoin(packetId);
  }}

  function tryStartXgbJoin(packetId) {{
    const packet = sim.packets.get(packetId);
    if (!packet || packet.xgbStarted) return;

    const requiredInputs = xgbRequiredInputs(packet);
    if (!requiredInputs.every((inputName) => packet.received.has(inputName))) return;

    packet.xgbStarted = true;
    packet.expectedXgbInputs = requiredInputs
      .map((inputName) => xgbInputByValue.get(inputName))
      .filter(Boolean);

    packet.expectedXgbInputs.forEach((routeConfig) => {{
      makeBranchToken(packetId, routeConfig.name, routeConfig.suffix);
    }});
    updateMealyStatus();
  }}

  function markXgbArrival(token) {{
    const packet = sim.packets.get(token.id);
    if (!packet || packet.xgbDecisionStarted) return;
    packet.xgbArrivals.add(token.routeName);
    const arrived = packet.expectedXgbInputs.every((routeConfig) => {{
      return packet.xgbArrivals.has(routeConfig.name);
    }});
    if (!arrived) return;

    packet.xgbDecisionStarted = true;
    makeBranchToken(token.id, "xgb_decision", "X");
    updateMealyStatus();
  }}

  function maybeContinueAfterRoute(token) {{
    if (token.routeName === "prep") {{
      markInputReady(token.id, "alpha_X_context");
      spawnCognitiveBranches(token.id);
      return false;
    }}

    if (token.routeName === "cluster_pi") {{
      const packet = sim.packets.get(token.id);
      if (packet) packet.received.add("cluster_context");
      tryStartSimilarityAssign(token.id);
      return false;
    }}

    if (token.routeName === "similarity_regime") {{
      const packet = sim.packets.get(token.id);
      if (packet) packet.received.add("similarity_R");
      tryStartSimilarityAssign(token.id);
      return false;
    }}

    if (token.routeName === "similarity_output") {{
      markInputReady(token.id, "gamma_cluster");
      return false;
    }}

    if (cognitiveOutputByRoute.has(token.routeName)) {{
      markInputReady(token.id, cognitiveOutputByRoute.get(token.routeName));
      return false;
    }}

    if (xgbInputRouteNames.has(token.routeName)) {{
      markXgbArrival(token);
      return false;
    }}

    if (
      token.routeName === "xgb_decision" &&
      (sim.forceUpdate || sim.homeostasis > sim.homeostasisThreshold)
    ) {{
      sim.forceUpdate = false;
      enterHomeostaticLearning();
      setRoute(token, "homeo");
      return true;
    }}

    if (token.routeName === "xgb_decision") {{
      sim.packets.delete(token.id);
      return false;
    }}

    if (token.routeName === "homeo") {{
      sim.updates += 1;
      sim.homeostasis = Math.max(0.18, sim.homeostasis - 0.46);
      sim.packets.delete(token.id);
      updateMealyStatus();
    }}

    return false;
  }}

  function updateToken(token, delta) {{
    if (token.done || !token.current) return;
    const item = token.current;
    const length = item.path.getTotalLength();
    token.progress += delta / token.duration;
    const point = item.path.getPointAtLength(length * Math.min(token.progress, 1));
    token.group.setAttribute("transform", `translate(${{point.x}} ${{point.y}})`);

    if (token.progress < 1) return;
    activateEdge(item);
    token.index += 1;
    token.progress = 0;
    token.current = token.segments[token.index] || null;

    if (!token.current && !maybeContinueAfterRoute(token)) {{
      token.done = true;
    }}
  }}

  function driftHomeostasis(delta) {{
    if (!isReady()) {{
      sim.homeostasis = Math.max(0.12, sim.homeostasis - delta * 0.000025);
      return;
    }}
    sim.homeostasis = Math.min(0.96, sim.homeostasis + delta * 0.000014);
  }}

  function frame(timestamp) {{
    if (!sim.lastFrame) sim.lastFrame = timestamp;
    const delta = timestamp - sim.lastFrame;
    sim.lastFrame = timestamp;

    if (sim.running) {{
      sim.spawnTimer += delta;
      if (sim.spawnTimer >= 720) {{
        makeToken();
        sim.spawnTimer = 0;
      }}
      driftHomeostasis(delta);
    }}

    sim.tokens.forEach((token) => updateToken(token, delta));
    sim.tokens = sim.tokens.filter((token) => {{
      if (!token.done) return true;
      token.group.remove();
      return false;
    }});
    updateMealyStatus();
    requestAnimationFrame(frame);
  }}

  function resetTokens() {{
    sim.running = false;
    sim.observations = 0;
    sim.homeostasis = 0.18;
    sim.forceUpdate = false;
    sim.updates = 0;
    sim.tokenId = 0;
    sim.packets.clear();
    sim.spawnTimer = 0;
    setReadyLearnedState(false);
    sim.tokens.forEach((token) => token.group.remove());
    sim.tokens = [];
    document.getElementById("mealy-toggle").textContent = "Start tokens";
    updateMealyStatus();
  }}

  document.getElementById("mealy-toggle").addEventListener("click", () => {{
    sim.running = !sim.running;
    document.getElementById("mealy-toggle").textContent = sim.running ? "Pause tokens" : "Start tokens";
  }});

  document.getElementById("mealy-step").addEventListener("click", makeToken);

  document.getElementById("mealy-stress").addEventListener("click", () => {{
    sim.homeostasis = Math.min(0.96, sim.homeostasis + 0.34);
    sim.forceUpdate = true;
    updateMealyStatus();
  }});

  document.getElementById("mealy-reset").addEventListener("click", resetTokens);

  document.getElementById("mealy-threshold").addEventListener("input", (event) => {{
    sim.readyThreshold = Number(event.target.value);
    updateMealyStatus();
  }});

  updateMealyStatus();
  requestAnimationFrame(frame);
}})();
  </script>
"""

    html_text = html_text.replace("</style>", f"{styles}\n  </style>")
    html_text = html_text.replace('<span id="status"></span>', f"{controls}    <span id=\"status\"></span>")
    html_text = html_text.replace("</body>", f"{script}\n</body>")
    return html_text


def render(
    output_path: Path | str = OUTPUT_PATH,
    source_graph_path: Path | str = DEFAULT_SOURCE_GRAPH_PATH,
) -> Path:
    """Render the exact graph with an animated Mealy-token overlay."""
    graph = build_exact_graph(source_graph_path)
    payload = _graph_payload(graph, GRAPH_STYLE, SVG_UNIT)
    source_name = _resolve_source_graph_path(source_graph_path).name
    html_text = _html_document(payload, GRAPH_STYLE, f"Mealy over {source_name}")
    html_text = _inject_mealy_overlay(html_text, _mealy_config())

    output = Path(output_path)
    output.write_text(html_text, encoding="utf-8")
    return output


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Render a Mealy-token overlay over a source cognitive graph."
    )
    parser.add_argument(
        "source_graph",
        nargs="?",
        default=str(DEFAULT_SOURCE_GRAPH_PATH),
        help="fichier Python exposant build_graph() ; défaut: Compilateur/main-v3.py",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=str(OUTPUT_PATH),
        help="fichier HTML de sortie ; défaut: mealy_homeostasie.html",
    )
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()
    path = render(output_path=args.output, source_graph_path=args.source_graph)
    print(f"Mealy HTML: {path}")


if __name__ == "__main__":
    main()
