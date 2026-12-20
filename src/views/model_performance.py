"""Model Performance Page — Simple, transparent evaluation of trained ML classifiers."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.charts import (
    build_confusion_matrix_chart,
    build_model_comparison_chart,
    build_roc_curve_chart,
)
from src.services import get_cached_metrics, get_champion_row
from src.styles import render_kpi_card, render_mock_banner


def render_model_analytics_page() -> None:
    """Render real model evaluation metrics in a clean, straightforward layout."""
    artifacts = get_cached_metrics()
    if not artifacts or not artifacts.get("comparison_table"):
        render_mock_banner(
            "No Model Metrics Found",
            "Train models first using `python train_model.py` to generate evaluation metrics.",
        )
        return

    metrics_df = pd.DataFrame(artifacts["comparison_table"])
    champ_name = artifacts.get("champion_model", "Gradient Boosting")
    champ_row = get_champion_row(artifacts)

    # Top Summary Cards for Champion Model
    if champ_row:
        k1, k2, k3, k4, k5 = st.columns(5)
        with k1:
            render_kpi_card("Champion Model", champ_row["Model"], "Highest ROC-AUC", "ShieldCheck", "primary")
        with k2:
            render_kpi_card("Accuracy", f"{champ_row['Accuracy']:.2%}", f"At τ = {artifacts.get('default_threshold', 0.50):.2f}", "CheckCircle", "primary")
        with k3:
            render_kpi_card("Precision", f"{champ_row['Precision']:.4f}", "Default class (1)", "Activity", "secondary")
        with k4:
            render_kpi_card("Recall", f"{champ_row['Recall']:.4f}", "Default capture", "Activity", "amber")
        with k5:
            render_kpi_card("ROC-AUC", f"{champ_row['ROC-AUC']:.4f}", f"F1: {champ_row['F1-Score']:.4f}", "BarChart3", "primary")

    st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

    # Metrics Table
    display_cols = [
        c for c in ["Model", "Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC", "PR-AUC"]
        if c in metrics_df.columns
    ]
    with st.container(border=True):
        st.markdown('<div class="cs-section-heading">Model Evaluation Summary</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="cs-section-sub">Evaluated on {artifacts.get("test_records", 6000):,} stratified held-out test records '
            f'(trained on {artifacts.get("train_records", 24000):,} records, τ = {artifacts.get("default_threshold", 0.50):.2f}).</div>',
            unsafe_allow_html=True,
        )
        fmt_map = {c: "{:.4f}" for c in display_cols if c != "Model"}
        st.dataframe(
            metrics_df[display_cols].style.format(fmt_map),
            width="stretch",
            hide_index=True,
        )

    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

    # Simple Useful Comparison Chart
    with st.container(border=True):
        st.plotly_chart(build_model_comparison_chart(metrics_df, height=345), width="stretch")

    st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

    # Optional Confusion Matrix & ROC Curve inspection
    col_cm, col_roc = st.columns([1, 1.25], gap="medium")
    with col_cm:
        with st.container(border=True):
            model_names = metrics_df["Model"].tolist()
            default_idx = model_names.index(champ_name) if champ_name in model_names else 0
            selected_model = st.selectbox(
                "Confusion Matrix Model",
                options=model_names,
                index=default_idx,
                key="perf_cm_model",
            )
            cm = artifacts.get("confusion_matrices", {}).get(selected_model)
            if cm:
                st.plotly_chart(build_confusion_matrix_chart(cm, selected_model), width="stretch")
    with col_roc:
        with st.container(border=True):
            roc_curves = artifacts.get("roc_curves", {})
            if roc_curves:
                roc_data = {
                    name: (vals["fpr"], vals["tpr"], vals["auc"])
                    for name, vals in roc_curves.items()
                }
                st.plotly_chart(build_roc_curve_chart(roc_data, height=388), width="stretch")
