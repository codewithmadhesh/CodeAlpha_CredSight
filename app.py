"""CredSight AI — Clean, Minimal Light Fintech Application.

All navigation lives exclusively in the collapsible left sidebar:
- Expanded (260px): full brand lockup, hamburger toggle, icon + label links, footer
- Collapsed (72px): icon-only rail with clear expand button and hover tooltips
- Mobile: native slide-in drawer supported cleanly without clipping
"""

from __future__ import annotations

import importlib
import streamlit as st

from src import styles as _styles
from src.icons import get_icon_svg
from src.services import get_cached_metrics

# Ensure hot-reloaded Streamlit sessions always pick up newly added style helpers
if not hasattr(_styles, "inject_sidebar_state_css") or not hasattr(_styles, "inject_custom_css"):
    _styles = importlib.reload(_styles)

from src.styles import inject_custom_css, inject_sidebar_state_css, render_page_header
from src.views.about_hub import render_about_hub
from src.views.dataset_explorer import render_dataset_explorer_page
from src.views.model_performance import render_model_analytics_page
from src.views.overview import render_overview_page
from src.views.prediction import render_prediction_page

NAV_ITEMS: list[dict[str, str]] = [
    {
        "name": "Overview",
        "label": "Overview",
        "icon": ":material/dashboard:",
        "subtitle": "Key portfolio figures, model accuracy, and credit risk distribution",
    },
    {
        "name": "Credit Assessment",
        "label": "Credit Assessment",
        "icon": ":material/verified_user:",
        "subtitle": "Evaluate an applicant using the trained credit scoring pipeline",
    },
    {
        "name": "Model Performance",
        "label": "Model Performance",
        "icon": ":material/analytics:",
        "subtitle": "Evaluation metrics and comparison across trained classifiers",
    },
    {
        "name": "Dataset Explorer",
        "label": "Dataset Explorer",
        "icon": ":material/table_chart:",
        "subtitle": "UCI Default of Credit Card Clients (ID: 350) overview, preview, and statistics",
    },
    {
        "name": "About",
        "label": "About",
        "icon": ":material/info:",
        "subtitle": "Project objectives, architecture, technologies, and machine learning workflow",
    },
]

PAGE_SUBTITLES: dict[str, str] = {item["name"]: item["subtitle"] for item in NAV_ITEMS}


def _set_page(page_name: str) -> None:
    st.session_state["credsight_nav"] = page_name


def _toggle_sidebar() -> None:
    st.session_state["sidebar_collapsed"] = not st.session_state.get("sidebar_collapsed", False)


def main() -> None:
    st.set_page_config(
        page_title="CredSight AI",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    if "credsight_nav" not in st.session_state:
        st.session_state["credsight_nav"] = "Overview"

    if "sidebar_collapsed" not in st.session_state:
        st.session_state["sidebar_collapsed"] = False

    # Normalize legacy route names if stored in an existing session
    legacy_map = {
        "Landing": "Overview",
        "Home": "Overview",
        "Analytics Dashboard": "Overview",
        "Model Intelligence": "Model Performance",
        "ML Intelligence": "Model Performance",
        "Data Explorer": "Dataset Explorer",
        "Explainable AI": "About",
        "Tools & Governance": "About",
    }
    if st.session_state["credsight_nav"] in legacy_map:
        st.session_state["credsight_nav"] = legacy_map[st.session_state["credsight_nav"]]

    is_collapsed: bool = bool(st.session_state["sidebar_collapsed"])
    active_page: str = st.session_state["credsight_nav"]
    artifacts = get_cached_metrics() or {}
    champ_name = artifacts.get("champion_model", "Gradient Boosting")

    inject_custom_css()
    inject_sidebar_state_css(is_collapsed)

    # ===== COLLAPSIBLE LEFT SIDEBAR =====
    with st.sidebar:
        if is_collapsed:
            # Collapsed icon-only rail: clear expand button at top-left
            st.button(
                "",
                icon=":material/menu:",
                key="sidebar_toggle_btn",
                on_click=_toggle_sidebar,
                help="Expand navigation sidebar",
                width="stretch",
            )

            st.markdown(
                f"""
                <div style="display:flex; justify-content:center; padding:0.45rem 0 0.75rem 0; margin-bottom:0.55rem; border-bottom:1px solid rgba(167,196,174,0.18);">
                    <div class="cs-brand-mark" title="CredSight AI">
                        {get_icon_svg("ShieldCheck", size=17, color="#FFFFFF")}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            for item in NAV_ITEMS:
                is_active = active_page == item["name"]
                st.button(
                    "",
                    icon=item["icon"],
                    key=f"sidebar_nav_{item['name']}",
                    type="primary" if is_active else "secondary",
                    on_click=_set_page,
                    args=(item["name"],),
                    help=item["label"],
                    width="stretch",
                )

            st.markdown(
                '<div class="cs-sidebar-footer-mini" title="CredSight AI v4.1">v4.1</div>',
                unsafe_allow_html=True,
            )
        else:
            # Expanded sidebar: hamburger toggle button at top-left + CredSight AI branding
            tog_col, brand_col = st.columns([0.26, 0.74], vertical_alignment="center")
            with tog_col:
                st.button(
                    "",
                    icon=":material/menu_open:",
                    key="sidebar_toggle_btn",
                    on_click=_toggle_sidebar,
                    help="Collapse sidebar to icon rail",
                    width="stretch",
                )
            with brand_col:
                st.markdown(
                    f"""
                    <div style="display:flex; align-items:center; gap:0.58rem; padding-left:0.15rem;">
                        <div class="cs-brand-mark">
                            {get_icon_svg("ShieldCheck", size=17, color="#FFFFFF")}
                        </div>
                        <div>
                            <div class="cs-brand-name">CredSight AI</div>
                            <div class="cs-brand-tag">Credit Risk Scoring</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown(
                '<div style="border-bottom:1px solid rgba(167,196,174,0.18); margin:0.65rem 0 0.75rem 0;"></div>'
                '<div class="cs-nav-label">Navigation</div>',
                unsafe_allow_html=True,
            )

            for item in NAV_ITEMS:
                is_active = active_page == item["name"]
                st.button(
                    item["label"],
                    icon=item["icon"],
                    key=f"sidebar_nav_{item['name']}",
                    type="primary" if is_active else "secondary",
                    on_click=_set_page,
                    args=(item["name"],),
                    help=item["label"],
                    width="stretch",
                )

            st.markdown(
                f"""
                <div class="cs-sidebar-footer">
                    <div style="color: #FFFFFF; font-weight: 600; margin-bottom: 0.15rem;">CredSight AI v4.1</div>
                    <div>Active Model: {champ_name}</div>
                    <div style="margin-top: 0.15rem;">Dataset: UCI ID 350</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ===== MAIN CONTENT AREA =====
    render_page_header(
        title=active_page,
        subtitle=PAGE_SUBTITLES.get(active_page, "Credit scoring and risk analysis"),
    )

    if active_page == "Overview":
        render_overview_page()
    elif active_page == "Credit Assessment":
        render_prediction_page()
    elif active_page == "Model Performance":
        render_model_analytics_page()
    elif active_page == "Dataset Explorer":
        render_dataset_explorer_page()
    elif active_page == "About":
        render_about_hub()


if __name__ == "__main__":
    main()
