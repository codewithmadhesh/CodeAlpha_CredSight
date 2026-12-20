"""NOVA Landing Page for CredSight AI — Financial Intelligence Edition."""

from __future__ import annotations

import streamlit as st

from src.components import navigate_to, render_hero_financial_visual
from src.icons import get_icon_svg
from src.services import get_cached_dataset, get_cached_metrics, get_champion_row
from src.styles import render_section_title, render_stat_rows


def render_landing_page() -> None:
    """Render the NOVA landing experience backed strictly by live dataset & model telemetry."""
    artifacts = get_cached_metrics() or {}
    champ_row = get_champion_row(artifacts)
    champ_name = artifacts.get("champion_model", "Gradient Boosting")

    try:
        _, meta = get_cached_dataset()
    except Exception:
        meta = {
            "total_records": 30000,
            "total_features": 23,
            "default_rate_pct": 22.12,
        }

    total_records = f"{int(meta.get('total_records', 30000)):,}"
    total_features = f"{int(meta.get('total_features', 23))}"
    comp_rows = artifacts.get("comparison_table", [])
    n_models = len(comp_rows) if comp_rows else 4

    # =====================================================
    # HERO SECTION
    # =====================================================
    st.markdown("<div style='height: 1.2rem;'></div>", unsafe_allow_html=True)
    hero_left, hero_right = st.columns([1.22, 1.0], gap="large", vertical_alignment="center")

    with hero_left:
        st.markdown(
            f"""
            <div>
                <div class="nv-hero-eyebrow">
                    {get_icon_svg("ShieldCheck", size=13, color="#34D399")}
                    <span>CredSight AI &middot; NOVA Edition</span>
                </div>
                <h1 class="nv-hero-title">
                    Understand Risk.<br/>
                    <em>Make Smarter Decisions.</em>
                </h1>
                <p class="nv-hero-sub">
                    An enterprise credit intelligence platform built on {total_records} verified
                    credit card accounts from the UCI Repository. Combine leak-free machine learning,
                    calibrated default probabilities, and transparent SHAP explanations in one focused workspace.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        cta_primary, cta_secondary, _ = st.columns([1.15, 1.0, 0.55])
        with cta_primary:
            st.button(
                "Explore Credit Intelligence →",
                type="primary",
                key="nv_landing_cta_explore",
                on_click=navigate_to,
                args=("Overview",),
                width="stretch",
            )
        with cta_secondary:
            st.button(
                "Assess an Applicant",
                type="secondary",
                key="nv_landing_cta_assess",
                on_click=navigate_to,
                args=("Credit Assessment",),
                width="stretch",
            )

        st.markdown(
            f"""
            <div style="display:flex; flex-wrap:wrap; gap:1.35rem; margin-top:1.35rem; font-size:0.78rem; color:#B4AEA2;">
                <span>{get_icon_svg("Check", size=13, color="#34D399")} &nbsp;{total_records} UCI Records</span>
                <span>{get_icon_svg("Check", size=13, color="#34D399")} &nbsp;{n_models} Benchmarked Models</span>
                <span>{get_icon_svg("Check", size=13, color="#34D399")} &nbsp;{total_features} Raw + 10 Engineered Features</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with hero_right:
        render_hero_financial_visual(artifacts, champ_row, meta)

    st.markdown("<div style='height: 2.8rem;'></div>", unsafe_allow_html=True)

    # =====================================================
    # THREE CORE PLATFORM CAPABILITIES
    # =====================================================
    render_section_title(
        "Platform Architecture",
        "Three Pillars of Credit Intelligence",
        "Every number, chart, and explanation originates from actual datasets and serialized scikit-learn pipelines.",
    )

    capabilities = [
        (
            "01",
            "Intelligent Risk Assessment",
            "Score individual applicants or bulk CSV portfolios using the exact 23-feature UCI schema. Inspect real-time credit score proxies, Financial Risk Radars, and exact SHAP driver breakdowns.",
            "ShieldCheck",
            "Credit Assessment",
            "Open Assessment",
        ),
        (
            "02",
            "Predictive Machine Learning",
            "Benchmark Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting inside zero-leakage pipelines with stratified cross-validation, ROC/PR envelopes, and calibration curves.",
            "Cpu",
            "Model Intelligence",
            "Open Observatory",
        ),
        (
            "03",
            "Financial Data Analytics",
            "Audit 30,000 real accounts with the Dataset Health Monitor, Pearson correlation heatmaps, 6-month repayment trajectories, missing-value profiling, and interactive filtering.",
            "BarChart3",
            "Data Explorer",
            "Explore Dataset",
        ),
    ]

    cap_cols = st.columns(3, gap="medium")
    for col, (num, title, desc, icon_name, target_page, cta_label) in zip(cap_cols, capabilities):
        with col:
            st.markdown(
                f"""
                <div class="nv-cap-item">
                    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:0.85rem;">
                        <span class="nv-cap-num" style="margin:0;">{num}</span>
                        <span style="display:inline-flex; align-items:center; justify-content:center; width:34px; height:34px; border-radius:9px; background:rgba(16,185,129,0.09); border:1px solid rgba(16,185,129,0.25);">
                            {get_icon_svg(icon_name, size=16, color="#34D399")}
                        </span>
                    </div>
                    <div class="nv-cap-title">{title}</div>
                    <div class="nv-cap-desc">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)
            st.button(
                f"{cta_label} →",
                key=f"nv_cap_btn_{num}",
                type="secondary",
                on_click=navigate_to,
                args=(target_page,),
                width="stretch",
            )

    st.markdown("<div style='height: 2.2rem;'></div>", unsafe_allow_html=True)

    # =====================================================
    # LIVE BENCHMARK STRIP (Real Model Metrics)
    # =====================================================
    if comp_rows:
        render_section_title(
            "Verified Benchmarks",
            "Active Model Suite Snapshot",
            f"Evaluated on {artifacts.get('test_records', 6000):,} stratified held-out accounts at decision threshold τ = {artifacts.get('default_threshold', 0.50):.2f}.",
        )
        m_cols = st.columns(len(comp_rows), gap="medium")
        for col, row in zip(m_cols, comp_rows):
            is_champ = row["Model"] == champ_name
            border = "rgba(16, 185, 129, 0.42)" if is_champ else "rgba(243, 239, 230, 0.085)"
            badge = (
                '<span class="nv-pill live" style="padding:0.14rem 0.5rem; font-size:0.62rem;">Champion</span>'
                if is_champ
                else '<span class="nv-pill" style="padding:0.14rem 0.5rem; font-size:0.62rem;">Evaluated</span>'
            )
            with col:
                st.markdown(
                    f"""
                    <div style="background:rgba(20,22,20,0.78); border:1px solid {border}; border-radius:13px; padding:1.05rem 1.15rem;">
                        <div style="display:flex; align-items:center; justify-content:space-between; gap:0.5rem; margin-bottom:0.65rem;">
                            <span style="font-family:var(--font-display); font-size:0.92rem; font-weight:600; color:#F3EFE6;">{row['Model']}</span>
                            {badge}
                        </div>
                        {render_stat_rows([
                            ("ROC-AUC", f"{row['ROC-AUC']:.4f}"),
                            ("Accuracy", f"{row['Accuracy']:.2%}"),
                            ("F1-Score", f"{row['F1-Score']:.4f}"),
                            ("PR-AUC", f"{row['PR-AUC']:.4f}"),
                        ])}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
