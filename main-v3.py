"""Main entry point for the compiled cognitive trading architecture graph."""

from graph_library import render_graph, render_interactive_graph, scale_positions
from lib_analyse_cognitive import afficher_registres_pdf, filter_graph_display, show_registres

NODE_MATH_EXPRESSION_PLACEHOLDER = "Lorem ipsum"


def build_graph():
    nodes = {
        # ====================================================
        # STRATEGY / SUPERVISION BRANCH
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

        # ====================================================
        # DATA BRANCH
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
        "alpha_Y_context": (r"$\alpha_Y^{ctx}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # CPD / VSN / ENCODER
        # ====================================================
        "CPD": (r"$\mathrm{CPD}_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_CPD": (r"$\beta_{CPD}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "VSN": (r"$\mathrm{VSN}_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_VSN": (r"$\beta_{VSN}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Enc_Cog": (r"$Enc_{Cog}$", "factor", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_enc": (r"$\beta_{Enc}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Dec_Gen": (r"$Dec_{Gen}$", "factor", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "S_dec": (r"$S_{Dec}$", "circle", "state", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_dec": (r"$\eta'_s{}_{t+1:t+W_p}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Dec_Gen_Sim": (r"$Dec_{Gen}^{sim}$", "factor", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "S_dec_sim": (r"$S_{Dec}^{sim}$", "circle", "state", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_dec_sim": (r"$\eta'_{s,sim}{}_{t+1:t+W_p}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # TIMEFM
        # ====================================================
        "TimeFM": (r"$TimeFM_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_FM": (r"$\beta_{FM}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "MultiTimeFM": (r"$\mathrm{MultiTimeFM}_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_MFM": (r"$\beta_{MFM}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # REGIME MEMORY
        # ====================================================
        "RegimeEncoder": (r"$\mathrm{RegimeEncoder}_{Cog}$", "factor", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_regime": (r"$\beta_{Reg}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Gen_Regime": (r"$Gen_{Reg}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "S_regime": (r"$S_{Reg}$", "circle", "state", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_regime": (r"$\eta'_{Reg}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Union_STM": (r"$\sqcup_{Reg,STM}$", "rectangle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_regime": (r"$\bar{\eta}_{Reg,STM}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "M_reg_STM": (r"$M_{Reg,STM}^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "STM_append": (r"$append_{Reg,STM}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_reg_STM_filled": (r"$M_{Reg,STM}^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "STM_read": (r"$read_{Reg,STM}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_STM": (r"$\bar{\eta}_{Reg,STM}^{read}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_STM": (r"$Per_{Reg,STM}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_STM": (r"$\alpha_{Reg,STM}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "M_reg_LTM": (r"$M_{Reg,LTM}^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "LTM_append": (r"$append_{Reg,LTM}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_reg_LTM_filled": (r"$M_{Reg,LTM}^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "LTM_read": (r"$read_{Reg,LTM}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_LTM": (r"$\bar{\eta}_{Reg,LTM}^{read}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_LTM": (r"$Per_{Reg,LTM}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_LTM": (r"$\alpha_{Reg,LTM}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Clustering_Pi": (r"$\mathrm{Clustering}_{\Pi}$", "factor", "automatisme", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_cluster": (r"$\beta_{cluster}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Gen_Cluster": (r"$Gen_{cluster}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "S_cluster": (r"$S_{cluster}$", "circle", "state", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_cluster": (r"$\eta'_{cluster}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Union_Learned": (r"$\sqcup_{Reg,learned}$", "rectangle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_learned": (r"$\bar{\eta}_{Reg,learned}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_reg_learned": (r"$M_{Reg,learned}^{t}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Learned_append": (r"$append_{Reg,learned}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "M_reg_learned_filled": (r"$M_{Reg,learned}^{t+1}$", "circle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Learned_read": (r"$read_{Reg,learned}$", "rectangle", "memory", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "eta_bar_learned_memory": (r"$\bar{\eta}_{Reg,learned}^{read}$", "circle", "phenomenal", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "Per_Learned": (r"$Per_{Reg,learned}$", "rectangle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "alpha_learned": (r"$\alpha_{Reg,learned}$", "circle", "perception", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Similarity_R": (r"$\mathrm{Similarity}_{R}$", "rectangle", "reflexe", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "gamma_cluster": (r"$\gamma_{cluster}$", "circle", "action", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Memory_Cog": (r"$Memory_{Cog}$", "factor", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_memory": (r"$\beta_{memory}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "CrossAttention": (r"$\mathrm{CrossAttention}_{Cog}$", "rectangle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_sim": (r"$\beta_{sim}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

        # ====================================================
        # XGB / ACTION
        # ====================================================
        "XGB": (r"$XGB_{\Pi}$", "factor", "automatisme", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "beta_proba": (r"$\beta_{proba}$", "circle", "cognition", NODE_MATH_EXPRESSION_PLACEHOLDER),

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
        # CRITIQUE / HOMEOSTASIS
        # ====================================================
        "Critic_action": (r"$\mathcal{C}_{r}^{\gamma}$", "rectangle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m_gamma": (r"$m_{\gamma}$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Critic_world": (r"$\mathcal{C}_{r}^{wm}$", "rectangle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m_wm": (r"$m_{wm}$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),

        "Critic_world_sim": (r"$\mathcal{C}_{r}^{wm,sim}$", "rectangle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),
        "m_wm_sim": (r"$m_{wm}^{sim}$", "circle", "critique", NODE_MATH_EXPRESSION_PLACEHOLDER),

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

    node_types = {}

    node_types.update(
        {
            "eta_strategy": "eta_other",
            "eta_market": "eta",
            "eta_dec": "eta_subj",
            "eta_dec_sim": "eta_subj",
            "eta_regime": "eta_subj",
            "eta_cluster": "eta_subj",
            "eta_bar_dataset": "eta_bar",
            "eta_bar_preprocess": "eta_bar",
            "eta_bar_norm": "eta_bar",
            "eta_bar_regime": "eta_bar",
            "eta_bar_STM": "eta_bar",
            "eta_bar_LTM": "eta_bar",
            "eta_bar_learned": "eta_bar",
            "eta_bar_learned_memory": "eta_bar",
            "alpha_dataset": "alpha",
            "alpha_X": "alpha",
            "alpha_prepared": "alpha",
            "alpha_X_context": "alpha",
            "alpha_Y_context": "alpha",
            "alpha_STM": "alpha",
            "alpha_LTM": "alpha",
            "alpha_learned": "alpha",
            "beta_CPD": "beta",
            "beta_VSN": "beta",
            "beta_enc": "beta",
            "beta_FM": "beta",
            "beta_MFM": "beta",
            "beta_regime": "beta",
            "beta_cluster": "beta",
            "beta_memory": "beta",
            "beta_sim": "beta",
            "beta_proba": "beta",
            "gamma_dataset": "gamma",
            "gamma_preprocess": "gamma",
            "gamma_norm": "gamma",
            "gamma_cluster": "gamma",
            "y_pred": "gamma",
            "y_pred_cluster": "gamma",
            "y_pred_brute": "gamma",
            "S_dec": "S",
            "S_dec_sim": "S",
            "S_regime": "S",
            "S_cluster": "S",
            "m_gamma": "m",
            "m_wm": "m",
            "m_wm_sim": "m",
            "m_xgb": "m",
            "m": "m",
            "z_H_R": "m",
            "s_H_R": "m",
            "vartheta_data": "vartheta",
            "vartheta_model": "vartheta",
            "vartheta_decision": "vartheta",
        }
    )

    node_notes = {key: key for key in nodes}
    node_notes.update(
        {
            "alpha_dataset": "supervision uniquement: contient X et Y, interdit aux modules decisionnels",
            "alpha_X_context": "contexte disponible au temps t, sans fuite temporelle",
            "alpha_Y_context": "contexte cible Y genere par f_eta_A et disponible au temps t",
            "beta_proba": "etat beta probabiliste produit par l'automatisme XGB",
            "Memory_Cog": "projection cognitive de la memoire lue en cle/valeur attentionnelle",
            "CrossAttention": "lecture attentionnelle: Q=beta_enc, K,V=beta_memory",
            "beta_sim": "memoire contextualisee par le present latent",
            "M_reg_STM": "memoire courte des regimes recents",
            "M_reg_LTM": "memoire longue des episodes historiques",
            "M_reg_learned": "memoire des regimes appris par clustering",
            "Clustering_Pi": "apprend les regimes clusters depuis la LTM",
            "Similarity_R": "assigne le regime courant STM au regime appris le plus similaire",
            "gamma_cluster": "assignation reflexe du regime courant a un cluster",
            "Dec_Gen_Sim": "decodeur generatif enrichi par la memoire contextualisee",
            "eta_dec_sim": "projection phenomenale issue de beta_enc et beta_sim",
            "vartheta_data": "controle homeostatique des reflexes de donnees",
            "vartheta_model": "controle homeostatique des modules cognitifs et automatismes",
            "vartheta_decision": "controle homeostatique des seuils et decisions",
        }
    )

    base_pos = {
        "eta_strategy": (-6.0, 8.0),
        "f_dataset": (-6.4, 5.3),
        "DatasetCreation": (-5.5, 4.1),
        "gamma_dataset": (-3.4, 4.1),
        "M_dataset_prior": (-7.0, 3.0),
        "Append_M_y": (-5.2, 3.0),
        "M_dataset": (-3.6, 3.0),
        "Read_M_y": (-3.6, 1.7),
        "eta_bar_dataset": (-5.3, 1.7),
        "Per_Dataset": (-6.9, 1.7),
        "alpha_dataset": (-6.9, 0.2),
        "eta_market": (1.5, 8.0),
        "DataGathering": (1.5, 6.7),
        "alpha_X": (1.5, 5.4),
        "f_preprocess": (0.2, 5.2),
        "Preprocess_Cog": (1.5, 4.1),
        "gamma_preprocess": (4.0, 4.1),
        "M_preprocess_prior": (1.4, 2.8),
        "Append_M_preprocess": (3.4, 2.8),
        "M_preprocess": (5.4, 2.8),
        "Read_M_preprocess": (5.4, 1.4),
        "eta_bar_preprocess": (3.4, 1.4),
        "Per_Preprocess": (1.4, 1.4),
        "alpha_prepared": (1.4, 0.0),
        "f_norm": (2.7, -0.1),
        "Norm_Cog": (1.4, -1.4),
        "gamma_norm": (3.4, -1.4),
        "M_norm_prior": (1.4, -2.8),
        "Append_M_norm": (3.4, -2.8),
        "M_norm": (5.4, -2.8),
        "Read_M_norm": (5.4, -4.2),
        "eta_bar_norm": (3.4, -4.2),
        "Per_Norm": (1.4, -4.2),
        "alpha_X_context": (1.5, -7.0),
        "alpha_Y_context": (-4.067, 0.192),
        "CPD": (-2.0, -9.0),
        "beta_CPD": (-2.0, -10.3),
        "VSN": (0.5, -9.0),
        "beta_VSN": (0.5, -10.3),
        "Enc_Cog": (3.0, -9.0),
        "beta_enc": (3.0, -10.3),
        "Dec_Gen": (5.2, -10.3),
        "S_dec": (5.2, -9.0),
        "eta_dec": (7.2, -10.3),
        "TimeFM": (-4.8, -9.0),
        "beta_FM": (-4.8, -10.3),
        "MultiTimeFM": (-7.2, -9.0),
        "beta_MFM": (-7.2, -10.3),
        "RegimeEncoder": (3.0, -12.5),
        "beta_regime": (5.0, -12.5),
        "Gen_Regime": (7.0, -12.5),
        "S_regime": (7.0, -11.2),
        "eta_regime": (9.0, -12.5),
        "Union_STM": (11.0, -14.0),
        "eta_bar_regime": (9.0, -15.2),
        "M_reg_STM": (7.0, -15.2),
        "STM_append": (9.0, -16.5),
        "M_reg_STM_filled": (11.0, -16.5),
        "STM_read": (11.0, -18.0),
        "eta_bar_STM": (9.0, -18.0),
        "Per_STM": (7.0, -18.0),
        "alpha_STM": (5.0, -18.0),
        "M_reg_LTM": (15.999, -15.207),
        "LTM_append": (16.0, -16.5),
        "M_reg_LTM_filled": (18.0, -16.5),
        "LTM_read": (18.0, -18.0),
        "eta_bar_LTM": (16.0, -18.0),
        "Per_LTM": (14.0, -18.0),
        "alpha_LTM": (12.598, -17.998),
        "Clustering_Pi": (8.726, -20.009),
        "beta_cluster": (10.0, -20.0),
        "Gen_Cluster": (12.0, -21.5),
        "S_cluster": (12.0, -22.8),
        "eta_cluster": (14.0, -21.5),
        "Union_Learned": (16.0, -21.5),
        "eta_bar_learned": (16.0, -23.0),
        "M_reg_learned": (14.0, -23.0),
        "Learned_append": (16.0, -24.3),
        "M_reg_learned_filled": (18.0, -24.3),
        "Learned_read": (18.0, -25.8),
        "eta_bar_learned_memory": (16.0, -25.8),
        "Per_Learned": (14.0, -25.8),
        "alpha_learned": (12.0, -25.8),
        "Similarity_R": (7.0, -25.8),
        "gamma_cluster": (4.8, -25.8),
        "Memory_Cog": (10.0, -28.0),
        "beta_memory": (7.8, -28.0),
        "CrossAttention": (5.5, -28.0),
        "beta_sim": (3.0, -28.0),
        "Dec_Gen_Sim": (5.2, -30.0),
        "S_dec_sim": (5.2, -31.3),
        "eta_dec_sim": (7.2, -30.0),
        "XGB": (0.0, -34.0),
        "beta_proba": (-2.5, -34.0),
        "f_threshold_cluster": (-4.8, -31.5),
        "ThresholdClustering": (-7.5, -31.5),
        "y_pred_cluster": (-10.0, -31.5),
        "f_threshold": (-4.8, -34.0),
        "Threshold": (-7.5, -34.0),
        "y_pred": (-10.0, -34.0),
        "f_threshold_brute": (-4.8, -36.5),
        "ThresholdBruteforce": (-7.5, -36.5),
        "y_pred_brute": (-10.0, -36.5),
        "Critic_action": (-12.8, -34.0),
        "m_gamma": (-15.0, -34.0),
        "Critic_world": (10.0, -10.3),
        "m_wm": (12.0, -10.3),
        "Critic_world_sim": (10.0, -30.0),
        "m_wm_sim": (12.0, -30.0),
        "Critic_xgb": (-2.5, -37.8),
        "m_xgb": (-5.0, -37.8),
        "m": (-17.0, -31.5),
        "ScoreBase": (-17.0, -29.7),
        "z_H_R": (-17.0, -27.9),
        "ScoreOp": (-17.0, -26.1),
        "s_H_R": (-17.0, -24.3),
        "H": (-17.0, -22.5),
        "vartheta_data": (-10.0, -20.0),
        "vartheta_model": (-6.0, -20.0),
        "vartheta_decision": (-2.0, -20.0),
    }

    edges = [
        # ====================================================
        # STRATEGY / SUPERVISION
        # ====================================================
        ("eta_strategy", "f_dataset", "information", r"$f_{\eta'_A}$"),
        ("f_dataset", "DatasetCreation", "reflex", r"$f_{\eta'_A}$"),
        ("alpha_prepared", "DatasetCreation", "reflex", r"$\alpha_X^{prep}$"),
        ("DatasetCreation", "gamma_dataset", "reflex", r"$\gamma_A$"),
        ("M_dataset_prior", "Append_M_y", "memory", r"$M_Y^{t}$"),
        ("gamma_dataset", "Append_M_y", "memory", r"$\gamma_A$"),
        ("Append_M_y", "M_dataset", "memory", r"$M_Y^{t+1}$"),
        ("M_dataset", "Read_M_y", "memory", r"$M_Y$"),
        ("Read_M_y", "eta_bar_dataset", "memory", r"$\bar{\eta}_{Y,X}^{sup}$"),
        ("eta_bar_dataset", "Per_Dataset", "perception", r"$Per$"),
        ("Per_Dataset", "alpha_dataset", "perception", r"$\alpha_{Y,X}^{sup}$"),
        ("Per_Dataset", "alpha_Y_context", "perception", r"$\alpha_Y^{ctx}$"),

        # ====================================================
        # DATA PIPELINE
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
        # COGNITIVE MODULES
        # ====================================================
        ("alpha_X_context", "CPD", "information", r"$Cog$"),
        ("CPD", "beta_CPD", "information", r"$\beta_{CPD}$"),

        ("alpha_X_context", "VSN", "information", r"$Cog$"),
        ("VSN", "beta_VSN", "information", r"$\beta_{VSN}$"),

        ("alpha_X_context", "Enc_Cog", "information", r"$Cog$"),
        ("Enc_Cog", "beta_enc", "information", r"$\beta_{Enc}$"),

        ("beta_enc", "Dec_Gen", "generation", r"$\beta_{Enc}$"),
        ("S_dec", "Dec_Gen", "state", r"$S_{Dec}$"),
        ("Dec_Gen", "eta_dec", "generation", r"$\eta'_s$"),

        ("alpha_Y_context", "TimeFM", "information", r"$Y_{\leq t}$"),
        ("TimeFM", "beta_FM", "information", r"$\beta_{FM}$"),

        ("alpha_X_context", "MultiTimeFM", "information", r"$X_{\leq t}^{multi}$"),
        ("MultiTimeFM", "beta_MFM", "information", r"$\beta_{MFM}$"),

        # ====================================================
        # REGIME MEMORY
        # ====================================================
        ("alpha_X_context", "RegimeEncoder", "information", r"$Cog$"),
        ("RegimeEncoder", "beta_regime", "information", r"$\beta_{Reg}$"),
        ("beta_regime", "Gen_Regime", "generation", r"$\beta_{Reg}$"),
        ("S_regime", "Gen_Regime", "state", r"$S_{Reg}$"),
        ("Gen_Regime", "eta_regime", "generation", r"$\eta'_{Reg}$"),

        ("eta_regime", "Union_STM", "information", r"$\eta'_{Reg}$"),
        ("Union_STM", "eta_bar_regime", "information", r"$\bar{\eta}_{Reg,STM}$"),
        ("M_reg_STM", "STM_append", "memory", r"$M_{Reg,STM}^{t}$"),
        ("eta_bar_regime", "STM_append", "memory", r"$\bar{\eta}_{Reg,STM}$"),
        ("STM_append", "M_reg_STM_filled", "memory", r"$M_{Reg,STM}^{t+1}$"),
        ("M_reg_STM_filled", "STM_read", "memory", r"$M_{Reg,STM}^{t+1}$"),
        ("STM_read", "eta_bar_STM", "memory", r"$\bar{\eta}_{Reg,STM}^{read}$"),
        ("eta_bar_STM", "Per_STM", "perception", r"$Per$"),
        ("Per_STM", "alpha_STM", "perception", r"$\alpha_{Reg,STM}$"),

        ("eta_regime", "LTM_append", "memory", r"$\eta'_{Reg}$"),
        ("M_reg_LTM", "LTM_append", "memory", r"$M_{Reg,LTM}^{t}$"),
        ("LTM_append", "M_reg_LTM_filled", "memory", r"$M_{Reg,LTM}^{t+1}$"),
        ("M_reg_LTM_filled", "LTM_read", "memory", r"$M_{Reg,LTM}^{t+1}$"),
        ("LTM_read", "eta_bar_LTM", "memory", r"$\bar{\eta}_{Reg,LTM}^{read}$"),
        ("eta_bar_LTM", "Per_LTM", "perception", r"$Per$"),
        ("Per_LTM", "alpha_LTM", "perception", r"$\alpha_{Reg,LTM}$"),

        ("alpha_LTM", "Clustering_Pi", "information", r"$\alpha_{Reg,LTM}$"),
        ("Clustering_Pi", "beta_cluster", "information", r"$\beta_{cluster}$"),
        ("beta_cluster", "Gen_Cluster", "generation", r"$\beta_{cluster}$"),
        ("S_cluster", "Gen_Cluster", "state", r"$S_{cluster}$"),
        ("Gen_Cluster", "eta_cluster", "generation", r"$\eta'_{cluster}$"),

        ("eta_cluster", "Union_Learned", "information", r"$\eta'_{cluster}$"),
        ("Union_Learned", "eta_bar_learned", "information", r"$\bar{\eta}_{Reg,learned}$"),
        ("M_reg_learned", "Learned_append", "memory", r"$M_{Reg,learned}^{t}$"),
        ("eta_bar_learned", "Learned_append", "memory", r"$\bar{\eta}_{Reg,learned}$"),
        ("Learned_append", "M_reg_learned_filled", "memory", r"$M_{Reg,learned}^{t+1}$"),
        ("M_reg_learned_filled", "Learned_read", "memory", r"$M_{Reg,learned}^{t+1}$"),
        ("Learned_read", "eta_bar_learned_memory", "memory", r"$\bar{\eta}_{Reg,learned}^{read}$"),
        ("eta_bar_learned_memory", "Per_Learned", "perception", r"$Per$"),
        ("Per_Learned", "alpha_learned", "perception", r"$\alpha_{Reg,learned}$"),

        ("alpha_STM", "Similarity_R", "reflex", r"$\alpha_{Reg,STM}$"),
        ("alpha_learned", "Similarity_R", "reflex", r"$\alpha_{Reg,learned}$"),
        ("Similarity_R", "gamma_cluster", "reflex", r"$\gamma_{cluster}$"),

        ("alpha_LTM", "Memory_Cog", "information", r"$Cog_{mem}$"),
        ("alpha_learned", "Memory_Cog", "information", r"$Cog_{learned}$"),
        ("Memory_Cog", "beta_memory", "information", r"$\beta_{memory}$"),

        ("beta_enc", "CrossAttention", "information", r"$Q=\beta_{Enc}$"),
        ("beta_memory", "CrossAttention", "information", r"$K,V=\beta_{memory}$"),
        ("CrossAttention", "beta_sim", "information", r"$Attn(Q,K,V)=\beta_{sim}$"),

        ("beta_enc", "Dec_Gen_Sim", "generation", r"$\beta_{Enc}$"),
        ("beta_sim", "Dec_Gen_Sim", "generation", r"$\beta_{sim}$"),
        ("S_dec_sim", "Dec_Gen_Sim", "state", r"$S_{Dec}^{sim}$"),
        ("Dec_Gen_Sim", "eta_dec_sim", "generation", r"$\eta'_{s,sim}$"),

        # ====================================================
        # XGB AUTOMATISM
        # ====================================================
        ("alpha_X_context", "XGB", "information", r"$\alpha_X^{ctx}$"),
        ("beta_CPD", "XGB", "information", r"$\beta_{CPD}$"),
        ("beta_VSN", "XGB", "information", r"$\beta_{VSN}$"),
        ("beta_enc", "XGB", "information", r"$\beta_{Enc}$"),
        ("beta_sim", "XGB", "information", r"$\beta_{sim}$"),
        ("gamma_cluster", "XGB", "information", r"$\gamma_{cluster}$"),
        ("beta_FM", "XGB", "information", r"$\beta_{FM}$"),
        ("beta_MFM", "XGB", "information", r"$\beta_{MFM}$"),
        ("XGB", "beta_proba", "information", r"$\beta_{proba}$"),

        # ====================================================
        # THRESHOLDS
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
        # CRITICS
        # ====================================================
        ("y_pred", "Critic_action", "critic", r"$y_{pred}$"),
        ("y_pred_cluster", "Critic_action", "critic", r"$y_{pred}^{cluster}$"),
        ("y_pred_brute", "Critic_action", "critic", r"$y_{pred}^{brute}$"),
        ("alpha_dataset", "Critic_action", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_action", "m_gamma", "critic", r"$m_{\gamma}$"),

        ("eta_dec", "Critic_world", "critic", r"$\eta'_s{}_{t+1:t+W_p}$"),
        ("alpha_dataset", "Critic_world", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_world", "m_wm", "critic", r"$m_{wm}$"),

        ("eta_dec_sim", "Critic_world_sim", "critic", r"$\eta'_{s,sim}{}_{t+1:t+W_p}$"),
        ("alpha_dataset", "Critic_world_sim", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_world_sim", "m_wm_sim", "critic", r"$m_{wm}^{sim}$"),

        ("beta_proba", "Critic_xgb", "critic", r"$\beta_{proba}$"),
        ("alpha_dataset", "Critic_xgb", "supervision", r"$\alpha_{Y,X}^{sup}$"),
        ("Critic_xgb", "m_xgb", "critic", r"$m_{XGB}$"),

        ("m_gamma", "m", "critic", r"$m_{\gamma}$"),
        ("m_wm", "m", "critic", r"$m_{wm}$"),
        ("m_wm_sim", "m", "critic", r"$m_{wm}^{sim}$"),
        ("m_xgb", "m", "critic", r"$m_{XGB}$"),

        # ====================================================
        # HOMEOSTASIS
        # ====================================================
        ("m", "ScoreBase", "reflex", r"$\mathcal{B}_{R}$"),
        ("ScoreBase", "z_H_R", "reflex", r"$z_{H_R}$"),
        ("z_H_R", "ScoreOp", "reflex", r"$\phi_R$"),
        ("ScoreOp", "s_H_R", "reflex", r"$s_{H_R}$"),
        ("s_H_R", "H", "reflex", r"$s_{H_R}$"),

        ("H", "vartheta_data", "control", r"$H\mapsto\vartheta_{data}$"),
        ("H", "vartheta_model", "control", r"$H\mapsto\vartheta_{model}$"),
        ("H", "vartheta_decision", "control", r"$H\mapsto\vartheta_{decision}$"),

        ("vartheta_data", "Preprocess_Cog", "control", r"$\vartheta_{prep}$"),
        ("vartheta_data", "Norm_Cog", "control", r"$\vartheta_{norm}$"),

        ("vartheta_model", "CPD", "control", r"$\vartheta_{CPD}$"),
        ("vartheta_model", "VSN", "control", r"$\vartheta_{VSN}$"),
        ("vartheta_model", "Enc_Cog", "control", r"$\vartheta_{Enc}$"),
        ("vartheta_model", "Dec_Gen", "control", r"$\vartheta_{Dec}$"),
        ("vartheta_model", "Dec_Gen_Sim", "control", r"$\vartheta_{Dec}^{sim}$"),
        ("vartheta_model", "TimeFM", "control", r"$\vartheta_{FM}$"),
        ("vartheta_model", "MultiTimeFM", "control", r"$\vartheta_{MFM}$"),
        ("vartheta_model", "RegimeEncoder", "control", r"$\vartheta_{Reg}$"),
        ("vartheta_model", "Clustering_Pi", "control", r"$\vartheta_{Clustering}$"),
        ("vartheta_model", "Similarity_R", "control", r"$\vartheta_{Similarity}$"),
        ("vartheta_model", "Memory_Cog", "control", r"$\vartheta_{Memory}$"),
        ("vartheta_model", "CrossAttention", "control", r"$\vartheta_{CrossAtt}$"),
        ("vartheta_model", "XGB", "control", r"$\vartheta_{XGB}$"),

        ("vartheta_decision", "Threshold", "control", r"$\vartheta_{\tau}$"),
        ("vartheta_decision", "ThresholdClustering", "control", r"$\vartheta_{\tau_c}$"),
        ("vartheta_decision", "ThresholdBruteforce", "control", r"$\vartheta_{\tau_b}$"),
    ]

    edge_draw_params = {
        ("alpha_X_context", "CPD"): dict(rad=-0.15),
        ("alpha_X_context", "VSN"): dict(rad=-0.08),
        ("alpha_X_context", "Enc_Cog"): dict(rad=0.08),
        ("alpha_Y_context", "TimeFM"): dict(rad=0.15),
        ("alpha_X_context", "MultiTimeFM"): dict(rad=0.22),
        ("alpha_X_context", "RegimeEncoder"): dict(rad=0.18),

        ("beta_enc", "CrossAttention"): dict(rad=-0.18, label_offset=(-0.30, 0.26)),
        ("beta_memory", "CrossAttention"): dict(rad=0.12, label_offset=(0.15, 0.28)),
        ("beta_sim", "XGB"): dict(rad=0.12),
        ("gamma_cluster", "XGB"): dict(rad=-0.14, label_offset=(0.20, -0.24)),

        ("beta_proba", "Threshold"): dict(rad=0.05),
        ("beta_proba", "ThresholdClustering"): dict(rad=0.15),
        ("beta_proba", "ThresholdBruteforce"): dict(rad=-0.15),

        ("y_pred", "Critic_action"): dict(rad=0.10, label_offset=(-0.20, 0.25)),
        ("y_pred_cluster", "Critic_action"): dict(rad=0.18, label_offset=(-0.20, 0.25)),
        ("y_pred_brute", "Critic_action"): dict(rad=-0.18, label_offset=(-0.20, -0.25)),

        ("eta_dec", "Critic_world"): dict(rad=-0.12, label_offset=(0.20, 0.30)),
        ("eta_dec_sim", "Critic_world_sim"): dict(rad=-0.12, label_offset=(0.20, 0.30)),

        ("m_wm", "m"): dict(rad=-0.20, label_offset=(0.35, -0.40)),
        ("m_wm_sim", "m"): dict(rad=-0.16, label_offset=(0.35, -0.35)),
        ("m_xgb", "m"): dict(rad=0.10, label_offset=(-0.20, -0.25)),

        ("s_H_R", "H"): dict(label_offset=(0.00, 0.24)),
        ("H", "vartheta_data"): dict(rad=0.18, label_offset=(0.10, 0.30)),
        ("H", "vartheta_model"): dict(rad=0.05, label_offset=(0.10, 0.30)),
        ("H", "vartheta_decision"): dict(rad=-0.18, label_offset=(0.10, 0.30)),

        ("vartheta_model", "XGB"): dict(rad=-0.16, label_offset=(0.30, 0.28)),
        ("vartheta_model", "Enc_Cog"): dict(rad=-0.12, label_offset=(0.28, 0.30)),
        ("vartheta_model", "CrossAttention"): dict(rad=-0.18, label_offset=(-0.30, 0.34)),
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

    interactive_path = render_interactive_graph(display_graph)
    print(f"Interactive HTML: {interactive_path}")

    registers_tex_path = afficher_registres_pdf(display_graph, compile_pdf=False)
    print(f"Registers TeX: {registers_tex_path}")

    try:
        output_path = render_graph(display_graph)
    except ModuleNotFoundError as exc:
        if exc.name != "matplotlib":
            raise
        print("PNG skipped: matplotlib is not installed in this Python environment.")
    else:
        print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
