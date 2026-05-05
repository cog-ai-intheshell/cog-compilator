"""Simple graph: dataset generation -> TimeFM -> XGB -> critic/homeostasis."""

from graph_library import render_graph, render_interactive_graph, scale_positions
from lib_analyse_cognitive import afficher_registres_pdf, filter_graph_display, show_registres


NODE_MATH_EXPRESSION_PLACEHOLDER = "Lorem ipsum"
INTERACTIVE_OUTPUT_PATH = "interactive_simple_timefm_xgb_graph.html"
REGISTERS_OUTPUT_DIR = "graph_registres_simple_pdf"
PNG_OUTPUT_PATH = "clean_simple_timefm_xgb_graph.png"


def build_graph():
    nodes = {
        # ====================================================
        # DATASET GENERATION / SUPERVISION
        # ====================================================
        "eta_strategy": (r"$\eta'_A$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "f_dataset": (r"$f_{\eta'_A}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "DatasetCreation": (r"$\mathrm{Dataset\ creation}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "gamma_dataset": (r"$\gamma_A$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_dataset_prior": (r"$M_Y^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Append_M_y": (r"$append_{M_Y}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_dataset": (r"$M_Y^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Read_M_y": (r"$read_{M_Y}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_dataset": (r"$\bar{\eta}_{Y,X}^{sup}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_Dataset": (r"$Per_{Y,X}^{sup}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_dataset": (r"$\alpha_{Y,X}^{sup}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_Y_context": (r"$\alpha_Y^{ctx}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # MARKET DATA PREPARATION
        # ====================================================
        "eta_market": (r"$\eta$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "DataGathering": (r"$\mathrm{Data\ gathering}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_X": (r"$\alpha_X$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "f_preprocess": (r"$f_{prep}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Preprocess_Cog": (r"$\mathrm{Data\ preprocessing}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "gamma_preprocess": (r"$\gamma_{prep}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_preprocess_prior": (r"$M_{prep}^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Append_M_preprocess": (r"$append_{M_{prep}}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_preprocess": (r"$M_{prep}^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Read_M_preprocess": (r"$read_{M_{prep}}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_preprocess": (r"$\bar{\eta}_{prep}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_Preprocess": (r"$Per_{prep}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_prepared": (r"$\alpha_X^{prep}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "f_norm": (r"$f_{norm}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Norm_Cog": (r"$\mathrm{Normalization}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "gamma_norm": (r"$\gamma_{norm}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_norm_prior": (r"$M_{norm}^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Append_M_norm": (r"$append_{M_{norm}}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_norm": (r"$M_{norm}^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Read_M_norm": (r"$read_{M_{norm}}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_norm": (r"$\bar{\eta}_{norm}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_Norm": (r"$Per_{norm}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_X_context": (r"$\alpha_X^{ctx}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # ONLY MODEL BLOCKS: TIMEFM + XGB
        # ====================================================
        "TimeFM": (r"$TimeFM_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_FM": (r"$\beta_{FM}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "XGB": (r"$XGB_{\Pi}$", "factor", "automatisme", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_proba": (r"$\beta_{proba}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # DECISIONS
        # ====================================================
        "f_threshold": (r"$f_{\tau}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Threshold": (r"$\mathrm{Threshold}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "y_pred": (r"$y_{pred}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "f_threshold_cluster": (r"$f_{\tau_c}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "ThresholdClustering": (r"$\mathrm{ThresholdClustering}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "y_pred_cluster": (r"$y_{pred}^{cluster}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "f_threshold_brute": (r"$f_{\tau_b}$", "function", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "ThresholdBruteforce": (r"$\mathrm{ThresholdBruteforce}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "y_pred_brute": (r"$y_{pred}^{brute}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # CRITIC / HOMEOSTASIS
        # ====================================================
        "Critic_action": (r"$\mathcal{C}_{r}^{\gamma}$", "rectangle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m_gamma": (r"$m_{\gamma}$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Critic_xgb": (r"$\mathcal{C}_{r}^{XGB}$", "rectangle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m_xgb": (r"$m_{XGB}$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m": (r"$m$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "ScoreBase": (r"$\mathcal{B}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "z_H_R": (r"$z_{H_R}$", "circle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "ScoreOp": (r"$\phi_R$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "s_H_R": (r"$s_{H_R}$", "circle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "H": (r"$H$", "rectangle", "homeostasie", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "vartheta_data": (r"$\vartheta_{data}$", "circle", "homeostasie", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "vartheta_model": (r"$\vartheta_{model}$", "circle", "homeostasie", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "vartheta_decision": (r"$\vartheta_{decision}$", "circle", "homeostasie", NODE_MATH_EXPRESSION_PLACEHOLDER),
    }

    node_types = {
        "eta_strategy": "eta_other",
        "eta_market": "eta",
        "eta_bar_dataset": "eta_bar",
        "eta_bar_preprocess": "eta_bar",
        "eta_bar_norm": "eta_bar",
        "alpha_dataset": "alpha",
        "alpha_Y_context": "alpha",
        "alpha_X": "alpha",
        "alpha_prepared": "alpha",
        "alpha_X_context": "alpha",
        "gamma_dataset": "gamma",
        "gamma_preprocess": "gamma",
        "gamma_norm": "gamma",
        "beta_FM": "beta",
        "beta_proba": "beta",
        "y_pred": "gamma",
        "y_pred_cluster": "gamma",
        "y_pred_brute": "gamma",
        "m_gamma": "m",
        "m_xgb": "m",
        "m": "m",
        "z_H_R": "m",
        "s_H_R": "m",
        "vartheta_data": "vartheta",
        "vartheta_model": "vartheta",
        "vartheta_decision": "vartheta",
    }

    node_notes = {key: key for key in nodes}
    node_notes.update(
        {
            "DatasetCreation": "cree le dataset supervise a partir de eta'_A et alpha_X_prep",
            "alpha_dataset": "supervision: contient X et Y. Sert a entrainer XGB et a critiquer les sorties, mais ne doit pas servir comme entree decisionnelle en inference",
            "alpha_Y_context": "contexte cible Y genere par f_eta_A et disponible au temps t pour TimeFM",
            "alpha_X_context": "contexte marche disponible au temps t, produit apres preprocessing et normalisation, sans fuite temporelle",
            "TimeFM": "module cognitif temporel: lit alpha_Y_context et produit une representation/prevision temporelle beta_FM",
            "XGB": "automatisme predictif: recoit alpha_dataset=(X,Y) pour l'entrainement, puis lit alpha_X_context et beta_FM en inference",
            "beta_proba": "etat beta probabiliste produit par XGB",
            "Critic_action": "critique des decisions produites par les seuils",
            "Critic_xgb": "critique probabiliste de beta_proba a partir de la supervision alpha_dataset",
            "vartheta_data": "controle homeostatique de la generation et preparation des donnees",
            "vartheta_model": "controle homeostatique de TimeFM et XGB",
            "vartheta_decision": "controle homeostatique des seuils",
        }
    )

    base_pos = {
        "eta_strategy": (-6.0, 8.0),
        "f_dataset": (-6.0, 6.5),
        "DatasetCreation": (-4.4, 5.0),
        "gamma_dataset": (-2.2, 5.0),
        "M_dataset_prior": (-6.5, 3.7),
        "Append_M_y": (-4.4, 3.7),
        "M_dataset": (-2.2, 3.7),
        "Read_M_y": (-2.2, 2.2),
        "eta_bar_dataset": (-4.4, 2.2),
        "Per_Dataset": (-6.5, 2.2),
        "alpha_dataset": (-6.5, 0.7),
        "alpha_Y_context": (-4.4, 0.7),

        "eta_market": (2.0, 8.0),
        "DataGathering": (2.0, 6.5),
        "alpha_X": (2.0, 5.0),
        "f_preprocess": (0.5, 5.0),
        "Preprocess_Cog": (2.0, 3.7),
        "gamma_preprocess": (4.2, 3.7),
        "M_preprocess_prior": (0.0, 2.2),
        "Append_M_preprocess": (2.0, 2.2),
        "M_preprocess": (4.2, 2.2),
        "Read_M_preprocess": (4.2, 0.7),
        "eta_bar_preprocess": (2.0, 0.7),
        "Per_Preprocess": (0.0, 0.7),
        "alpha_prepared": (0.0, -0.8),

        "f_norm": (1.7, -0.8),
        "Norm_Cog": (0.0, -2.2),
        "gamma_norm": (2.2, -2.2),
        "M_norm_prior": (0.0, -3.7),
        "Append_M_norm": (2.2, -3.7),
        "M_norm": (4.4, -3.7),
        "Read_M_norm": (4.4, -5.2),
        "eta_bar_norm": (2.2, -5.2),
        "Per_Norm": (0.0, -5.2),
        "alpha_X_context": (0.0, -7.0),

        "TimeFM": (-4.4, -2.2),
        "beta_FM": (-4.4, -4.0),
        "XGB": (-1.2, -10.0),
        "beta_proba": (-3.9, -10.0),

        "f_threshold_cluster": (-6.5, -7.5),
        "ThresholdClustering": (-8.8, -7.5),
        "y_pred_cluster": (-11.2, -7.5),

        "f_threshold": (-6.5, -10.0),
        "Threshold": (-8.8, -10.0),
        "y_pred": (-11.2, -10.0),

        "f_threshold_brute": (-6.5, -12.5),
        "ThresholdBruteforce": (-8.8, -12.5),
        "y_pred_brute": (-11.2, -12.5),

        "Critic_action": (-13.8, -10.0),
        "m_gamma": (-16.0, -10.0),
        "Critic_xgb": (-3.9, -13.5),
        "m_xgb": (-6.2, -13.5),
        "m": (-18.0, -12.0),

        "ScoreBase": (-17.964, -9.708),
        "z_H_R": (-17.991, -8.607),
        "ScoreOp": (-17.954, -7.404),
        "s_H_R": (-17.92, -6.294),
        "H": (-17.915, -5.069),
        "vartheta_data": (-17.492, -2.855),
        "vartheta_model": (-15.586, -3.579),
        "vartheta_decision": (-15.512, -4.775),
    }

    edges = [
        # ====================================================
        # DATASET GENERATION / SUPERVISION
        # ====================================================
        ("eta_strategy", "f_dataset", "information", r"$f_{\eta'_A}$"),
        ("f_dataset", "DatasetCreation", "reflex", r"$f_{\eta'_A}$"),
        ("alpha_prepared", "DatasetCreation", "reflex", r"$\alpha_X^{prep}$"),
        ("DatasetCreation", "gamma_dataset", "reflex", r"$\gamma_A$"),

        ("M_dataset_prior", "Append_M_y", "memory", r"$M_Y^{t}$"),
        ("gamma_dataset", "Append_M_y", "memory", r"$\gamma_A$"),
        ("Append_M_y", "M_dataset", "memory", r"$M_Y^{t+1}$"),
        ("M_dataset", "Read_M_y", "memory", r"$M_Y^{t+1}$"),
        ("Read_M_y", "eta_bar_dataset", "memory", r"$\bar{\eta}_{Y,X}^{sup}$"),
        ("eta_bar_dataset", "Per_Dataset", "perception", r"$Per$"),
        ("Per_Dataset", "alpha_dataset", "perception", r"$\alpha_{Y,X}^{sup}$"),
        ("Per_Dataset", "alpha_Y_context", "perception", r"$\alpha_Y^{ctx}$"),

        # ====================================================
        # MARKET DATA PREPARATION
        # ====================================================
        ("eta_market", "DataGathering", "perception", r"$Per$"),
        ("DataGathering", "alpha_X", "perception", r"$\alpha_X$"),

        ("alpha_X", "Preprocess_Cog", "reflex", r"$\alpha_X$"),
        ("f_preprocess", "Preprocess_Cog", "reflex", r"$f_{prep}$"),
        ("Preprocess_Cog", "gamma_preprocess", "reflex", r"$\gamma_{prep}$"),

        ("M_preprocess_prior", "Append_M_preprocess", "memory", r"$M_{prep}^{t}$"),
        ("gamma_preprocess", "Append_M_preprocess", "memory", r"$\gamma_{prep}$"),
        ("Append_M_preprocess", "M_preprocess", "memory", r"$M_{prep}^{t+1}$"),
        ("M_preprocess", "Read_M_preprocess", "memory", r"$M_{prep}^{t+1}$"),
        ("Read_M_preprocess", "eta_bar_preprocess", "memory", r"$\bar{\eta}_{prep}$"),
        ("eta_bar_preprocess", "Per_Preprocess", "perception", r"$Per$"),
        ("Per_Preprocess", "alpha_prepared", "perception", r"$\alpha_X^{prep}$"),

        ("alpha_prepared", "Norm_Cog", "reflex", r"$\alpha_X^{prep}$"),
        ("f_norm", "Norm_Cog", "reflex", r"$f_{norm}$"),
        ("Norm_Cog", "gamma_norm", "reflex", r"$\gamma_{norm}$"),

        ("M_norm_prior", "Append_M_norm", "memory", r"$M_{norm}^{t}$"),
        ("gamma_norm", "Append_M_norm", "memory", r"$\gamma_{norm}$"),
        ("Append_M_norm", "M_norm", "memory", r"$M_{norm}^{t+1}$"),
        ("M_norm", "Read_M_norm", "memory", r"$M_{norm}^{t+1}$"),
        ("Read_M_norm", "eta_bar_norm", "memory", r"$\bar{\eta}_{norm}$"),
        ("eta_bar_norm", "Per_Norm", "perception", r"$Per$"),
        ("Per_Norm", "alpha_X_context", "perception", r"$\alpha_X^{ctx}$"),

        # ====================================================
        # TIMEFM AND XGB
        # ====================================================
        ("alpha_Y_context", "TimeFM", "information", r"$Y_{\leq t}$"),
        ("TimeFM", "beta_FM", "information", r"$\beta_{FM}$"),

        # XGB training / inference.
        ("alpha_dataset", "XGB", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("alpha_X_context", "XGB", "information", r"$\alpha_X^{ctx}$"),
        ("beta_FM", "XGB", "information", r"$\beta_{FM}$"),
        ("XGB", "beta_proba", "information", r"$\beta_{proba}$"),

        # ====================================================
        # DECISIONS
        # ====================================================
        ("beta_proba", "Threshold", "reflex", r"$\beta_{proba}$"),
        ("f_threshold", "Threshold", "reflex", r"$f_{\tau}$"),
        ("Threshold", "y_pred", "reflex", r"$\gamma$"),

        ("beta_proba", "ThresholdClustering", "reflex", r"$\beta_{proba}$"),
        ("f_threshold_cluster", "ThresholdClustering", "reflex", r"$f_{\tau_c}$"),
        ("ThresholdClustering", "y_pred_cluster", "reflex", r"$\gamma^{cluster}$"),

        ("beta_proba", "ThresholdBruteforce", "reflex", r"$\beta_{proba}$"),
        ("f_threshold_brute", "ThresholdBruteforce", "reflex", r"$f_{\tau_b}$"),
        ("ThresholdBruteforce", "y_pred_brute", "reflex", r"$\gamma^{brute}$"),

        # ====================================================
        # CRITIC AND HOMEOSTASIS
        # ====================================================
        ("y_pred", "Critic_action", "critic", r"$y_{pred}$"),
        ("y_pred_cluster", "Critic_action", "critic", r"$y_{pred}^{cluster}$"),
        ("y_pred_brute", "Critic_action", "critic", r"$y_{pred}^{brute}$"),
        ("alpha_dataset", "Critic_action", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_action", "m_gamma", "critic", r"$m_{\gamma}$"),

        ("beta_proba", "Critic_xgb", "critic", r"$\beta_{proba}$"),
        ("alpha_dataset", "Critic_xgb", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_xgb", "m_xgb", "critic", r"$m_{XGB}$"),

        ("m_gamma", "m", "critic", r"$m_{\gamma}$"),
        ("m_xgb", "m", "critic", r"$m_{XGB}$"),

        ("m", "ScoreBase", "reflex", r"$\mathcal{B}_{R}$"),
        ("ScoreBase", "z_H_R", "reflex", r"$z_{H_R}$"),
        ("z_H_R", "ScoreOp", "reflex", r"$\phi_R$"),
        ("ScoreOp", "s_H_R", "reflex", r"$s_{H_R}$"),
        ("s_H_R", "H", "reflex", r"$s_{H_R}$"),

        # ====================================================
        # HOMEOSTATIC CONTROLS
        # ====================================================
        ("H", "vartheta_data", "control", r"$H\mapsto\vartheta_{data}$"),
        ("H", "vartheta_model", "control", r"$H\mapsto\vartheta_{model}$"),
        ("H", "vartheta_decision", "control", r"$H\mapsto\vartheta_{decision}$"),

        ("vartheta_data", "DatasetCreation", "control", r"$\vartheta_{dataset}$"),
        ("vartheta_data", "Preprocess_Cog", "control", r"$\vartheta_{prep}$"),
        ("vartheta_data", "Norm_Cog", "control", r"$\vartheta_{norm}$"),

        ("vartheta_model", "TimeFM", "control", r"$\vartheta_{FM}$"),
        ("vartheta_model", "XGB", "control", r"$\vartheta_{XGB}$"),

        ("vartheta_decision", "Threshold", "control", r"$\vartheta_{\tau}$"),
        ("vartheta_decision", "ThresholdClustering", "control", r"$\vartheta_{\tau_c}$"),
        ("vartheta_decision", "ThresholdBruteforce", "control", r"$\vartheta_{\tau_b}$"),
    ]

    edge_draw_params = {
        ("alpha_prepared", "DatasetCreation"): dict(rad=0.18, label_offset=(0.10, 0.25)),
        ("alpha_Y_context", "TimeFM"): dict(rad=0.10),

        ("alpha_dataset", "XGB"): dict(rad=0.20, label_offset=(0.20, 0.30)),
        ("alpha_X_context", "XGB"): dict(rad=-0.14),
        ("beta_FM", "XGB"): dict(rad=0.12),

        ("beta_proba", "Threshold"): dict(rad=0.05),
        ("beta_proba", "ThresholdClustering"): dict(rad=0.15),
        ("beta_proba", "ThresholdBruteforce"): dict(rad=-0.15),

        ("y_pred", "Critic_action"): dict(rad=0.10, label_offset=(-0.20, 0.25)),
        ("y_pred_cluster", "Critic_action"): dict(rad=0.18, label_offset=(-0.20, 0.25)),
        ("y_pred_brute", "Critic_action"): dict(rad=-0.18, label_offset=(-0.20, -0.25)),

        ("m_xgb", "m"): dict(rad=0.10, label_offset=(-0.20, -0.25)),
        ("s_H_R", "H"): dict(label_offset=(0.00, 0.24)),

        ("H", "vartheta_data"): dict(rad=0.18, label_offset=(0.10, 0.30)),
        ("H", "vartheta_model"): dict(rad=0.05, label_offset=(0.10, 0.30)),
        ("H", "vartheta_decision"): dict(rad=-0.18, label_offset=(0.10, 0.30)),

        ("vartheta_model", "TimeFM"): dict(rad=-0.14, label_offset=(0.30, 0.28)),
        ("vartheta_model", "XGB"): dict(rad=-0.16, label_offset=(0.30, 0.28)),
    }

    return {
        "nodes": nodes,
        "node_types": node_types,
        "edges": edges,
        "node_notes": node_notes,
        "positions": scale_positions(base_pos),
        "base_positions": base_pos,
        "edge_draw_params": edge_draw_params,
    }


def main():
    graph = build_graph()
    display_graph = filter_graph_display(graph)

    show_registres(display_graph)

    interactive_path = render_interactive_graph(
        display_graph,
        output_path=INTERACTIVE_OUTPUT_PATH,
        title="Simple TimeFM-XGB homeostatic graph",
    )
    print(f"Interactive HTML: {interactive_path}")

    registers_tex_path = afficher_registres_pdf(
        display_graph,
        output_dir=REGISTERS_OUTPUT_DIR,
        compile_pdf=False,
    )
    print(f"Registers TeX: {registers_tex_path}")

    try:
        output_path = render_graph(display_graph, output_path=PNG_OUTPUT_PATH)
    except ModuleNotFoundError as exc:
        if exc.name != "matplotlib":
            raise
        print("PNG skipped: matplotlib is not installed in this Python environment.")
    else:
        print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()