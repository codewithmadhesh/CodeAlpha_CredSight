"""Overview Page — Clean, minimal dashboard for CredSight AI."""

from __future__ import annotations

import streamlit as st

from src.charts import build_risk_distribution_donut
from src.services import get_cached_dataset, get_cached_metrics, get_champion_row
from src.styles import render_kpi_card, render_mock_banner, render_stat_rows


def render_overview_page() -> None:
    """Render a simple, uncluttered Overview dashboard using real dataset & model metrics."""
    try:
        df, meta = get_cached_dataset()
    except Exception as e:
        render_mock_banner("Dataset Unavailable", f"Could not load the UCI dataset: {e}")
        return

    artifacts = get_cached_metrics() or {}
    champ_row = get_champion_row(artifacts)
    champ_name = artifacts.get("champion_model", "Not Trained")
    champ_acc = f"{champ_row['Accuracy']:.2%}" if champ_row else "N/A"
    champ_auc = f"{champ_row['ROC-AUC']:.4f}" if champ_row else "N/A"
    test_records = int(artifacts.get("test_records", 6000))

    total_records = len(df)
    defaults = int((df["default"] == 1).sum())
    non_defaults = int((df["default"] == 0).sum())
    default_pct = (defaults / total_records) * 100.0 if total_records else 0.0

    # Welcome Card
    with st.container(border=True):
        st.markdown(
            """
            <div style="font-size: 1.08rem; font-weight: 600; color: #202B27; margin-bottom: 0.35rem;">
                Welcome to CredSight AI
            </div>
            <div style="font-size: 0.9rem; color: #77817B; line-height: 1.55; max-width: 780px;">
                CredSight AI is a machine learning credit scoring and risk prediction platform built on the
                <strong style="color: #202B27;">UCI Default of Credit Card Clients Dataset (ID: 350)</strong>.
                Use the left sidebar to assess an applicant, review model evaluation metrics, explore the dataset,
                or read how the system works.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 0.8rem;'></div>", unsafe_allow_html=True)

    # Summary KPI Row (4 clean cards)
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card(
            "Total Dataset Records",
            f"{total_records:,}",
            f"{meta.get('total_features', 23)} features + target",
            "Database",
            "primary",
        )
    with k2:
        render_kpi_card(
            "Model Accuracy",
            champ_acc,
            f"{champ_name} (τ = {artifacts.get('default_threshold', 0.50):.2f})",
            "CheckCircle",
            "primary",
        )
    with k3:
        render_kpi_card(
            "Non-Default Accounts",
            f"{non_defaults:,}",
            f"{100.0 - default_pct:.1f}% of dataset",
            "ShieldCheck",
            "primary",
        )
    with k4:
        render_kpi_card(
            "Default Accounts",
            f"{defaults:,}",
            f"{default_pct:.1f}% observed default rate",
            "ShieldAlert",
            "danger",
        )

    st.markdown("<div style='height: 0.85rem;'></div>", unsafe_allow_html=True)

    # Credit Risk Distribution + Concise Summary Snapshot
    col_chart, col_summary = st.columns([1.2, 1], gap="medium")
    with col_chart:
        with st.container(border=True):
            st.plotly_chart(
                build_risk_distribution_donut(non_defaults=non_defaults, defaults=defaults, height=300),
                width="stretch",
            )

    with col_summary:
        with st.container(border=True):
            st.markdown(
                """
                <div class="cs-section-heading">System Snapshot</div>
                <div class="cs-section-sub">Key facts from the active dataset and trained pipeline.</div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                render_stat_rows(
                    [
                        ("Primary Dataset", "UCI Credit Card (ID: 350)"),
                        ("Total Records", f"{total_records:,}"),
                        ("Held-Out Test Set", f"{test_records:,} accounts"),
                        ("Champion Model", champ_name),
                        ("Test ROC-AUC", champ_auc),
                        ("Missing Values", str(int(df.isna().sum().sum()))),
                        ("Median Credit Limit", f"NT$ {int(df['limit_bal'].median()):,}"),
                    ]
                ),
                unsafe_allow_html=True,
            )
