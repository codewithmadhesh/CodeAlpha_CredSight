"""CredSight AI — Clean Minimal Light Fintech Design System.

Palette:
- Main background:   #F5F6F2
- Sidebar:           #172B26
- Primary accent:    #3C8065
- Secondary accent:  #A7C4AE
- Cards:             #FFFFFF
- Main text:         #202B27
- Secondary text:    #77817B
- Borders:           #E5EAE5
"""

from __future__ import annotations

import html

import streamlit as st

from src.icons import get_icon_svg


def inject_custom_css() -> None:
    """Inject the minimal light fintech CSS stylesheet."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

        :root {
            --bg-main: #F5F6F2;
            --bg-sidebar: #172B26;
            --bg-card: #FFFFFF;
            --accent-primary: #3C8065;
            --accent-primary-hover: #316B54;
            --accent-secondary: #A7C4AE;
            --text-main: #202B27;
            --text-secondary: #77817B;
            --border-color: #E5EAE5;
            --risk-low-bg: #EAF3EE;
            --risk-low-fg: #28614B;
            --risk-low-bd: #BFD8C8;
            --risk-mod-bg: #FBF4E4;
            --risk-mod-fg: #8C6318;
            --risk-mod-bd: #EBD8AE;
            --risk-high-bg: #FBECEC;
            --risk-high-fg: #9E2E2E;
            --risk-high-bd: #EAC6C6;
            --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
        }

        /* Base typography and background */
        html, body, [class*="css"] {
            font-family: var(--font-sans);
            color: var(--text-main);
            -webkit-font-smoothing: antialiased;
        }

        .stApp {
            background-color: var(--bg-main);
        }

        /* Keep header unobtrusive while preserving mobile sidebar toggle */
        #MainMenu, footer { visibility: hidden; }
        header[data-testid="stHeader"] {
            background: transparent;
            border-bottom: none;
        }

        .block-container {
            padding-top: 1.75rem;
            padding-bottom: 3rem;
            padding-left: clamp(1.25rem, 3vw, 2.5rem);
            padding-right: clamp(1.25rem, 3vw, 2.5rem);
            max-width: 100% !important;
            transition: padding 0.24s ease;
        }

        .cs-mono {
            font-family: var(--font-mono);
            font-variant-numeric: tabular-nums;
        }

        /* ===== COLLAPSIBLE LEFT SIDEBAR ===== */
        section[data-testid="stSidebar"] {
            background-color: var(--bg-sidebar) !important;
            border-right: 1px solid #12221E !important;
            transition: width 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                        min-width 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                        max-width 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
            overflow-x: hidden !important;
        }

        /* Keep Streamlit's main flex sibling automatically expanding */
        section[data-testid="stMain"],
        div[data-testid="stAppViewContainer"] > section:not([data-testid="stSidebar"]) {
            flex: 1 1 auto !important;
            min-width: 0 !important;
            transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
        }

        section[data-testid="stSidebar"] > div:first-child {
            padding-top: 0.9rem;
            padding-left: 0.75rem;
            padding-right: 0.75rem;
            display: flex;
            flex-direction: column;
            min-height: 100vh;
            transition: padding 0.24s ease;
        }

        /* Hide Streamlit's duplicate internal collapse arrow on desktop so our toggle is primary */
        @media (min-width: 769px) {
            button[data-testid="stSidebarCollapseButton"],
            div[data-testid="stSidebarCollapseButton"] {
                display: none !important;
            }
        }

        /* Ensure mobile reopen control stays visible and matches theme */
        div[data-testid="collapsedControl"] button,
        button[data-testid="stExpandSidebarButton"] {
            background-color: var(--bg-sidebar) !important;
            color: #FFFFFF !important;
            border-radius: 6px !important;
            border: 1px solid #12221E !important;
        }

        /* Brand lockup inside sidebar */
        .cs-brand {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            padding: 0.15rem 0 0.95rem 0;
            margin-bottom: 0.85rem;
            border-bottom: 1px solid rgba(167, 196, 174, 0.18);
            white-space: nowrap;
            overflow: hidden;
        }

        .cs-brand-mark {
            width: 32px;
            height: 32px;
            border-radius: 7px;
            background-color: var(--accent-primary);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }

        .cs-brand-name {
            font-size: 1rem;
            font-weight: 700;
            color: #FFFFFF;
            letter-spacing: -0.015em;
            line-height: 1.15;
        }

        .cs-brand-tag {
            font-size: 0.68rem;
            color: var(--accent-secondary);
            letter-spacing: 0.02em;
            margin-top: 0.1rem;
        }

        .cs-nav-label {
            font-size: 0.67rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: rgba(167, 196, 174, 0.65);
            margin: 0.2rem 0 0.5rem 0.45rem;
            white-space: nowrap;
        }

        /* Sidebar navigation & toggle buttons */
        section[data-testid="stSidebar"] .stButton > button {
            background-color: transparent !important;
            border: 1px solid transparent !important;
            color: #D7E2DC !important;
            border-radius: 6px !important;
            padding: 0.56rem 0.78rem !important;
            font-size: 0.87rem !important;
            font-weight: 500 !important;
            justify-content: flex-start !important;
            text-align: left !important;
            margin-bottom: 0.2rem !important;
            box-shadow: none !important;
            min-height: 2.35rem !important;
            white-space: nowrap !important;
            transition: background-color 0.16s ease, color 0.16s ease, padding 0.2s ease !important;
        }

        section[data-testid="stSidebar"] .stButton > button:hover {
            background-color: rgba(167, 196, 174, 0.14) !important;
            color: #FFFFFF !important;
            border-color: transparent !important;
        }

        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: var(--accent-primary) !important;
            color: #FFFFFF !important;
            border: 1px solid var(--accent-primary) !important;
            font-weight: 600 !important;
        }

        section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
            background-color: var(--accent-primary-hover) !important;
            border-color: var(--accent-primary-hover) !important;
        }

        section[data-testid="stSidebar"] .stButton > button span[data-testid="stIconMaterial"] {
            font-size: 1.15rem !important;
        }

        section[data-testid="stSidebar"] svg {
            color: #D7E2DC !important;
        }

        /* Toggle button accent styling */
        div[class*="st-key-sidebar_toggle_btn"] .stButton > button {
            background-color: rgba(167, 196, 174, 0.10) !important;
            border: 1px solid rgba(167, 196, 174, 0.22) !important;
            color: #FFFFFF !important;
            padding: 0.42rem !important;
            justify-content: center !important;
            min-height: 2.15rem !important;
            margin-bottom: 0 !important;
        }
        div[class*="st-key-sidebar_toggle_btn"] .stButton > button:hover {
            background-color: var(--accent-primary) !important;
            border-color: var(--accent-primary) !important;
        }

        .cs-sidebar-footer {
            margin-top: auto;
            padding-top: 0.9rem;
            padding-bottom: 0.8rem;
            border-top: 1px solid rgba(167, 196, 174, 0.18);
            font-size: 0.72rem;
            color: rgba(167, 196, 174, 0.72);
            line-height: 1.5;
            white-space: nowrap;
            overflow: hidden;
        }

        .cs-sidebar-footer-mini {
            margin-top: auto;
            padding-top: 0.75rem;
            padding-bottom: 0.75rem;
            border-top: 1px solid rgba(167, 196, 174, 0.18);
            font-size: 0.68rem;
            font-weight: 600;
            color: rgba(167, 196, 174, 0.78);
            text-align: center;
        }

        /* ===== CARDS & FORMS ===== */
        div[data-testid="stVerticalBlockBorderWrapper"] > div,
        div[data-testid="stForm"] {
            background-color: var(--bg-card) !important;
            border: 1px solid var(--border-color) !important;
            border-radius: 8px !important;
            padding: 1.25rem 1.35rem !important;
            box-shadow: 0 1px 2px rgba(32, 43, 39, 0.03) !important;
        }

        /* ===== INPUTS & CONTROLS ===== */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stSelectbox > div > div,
        .stMultiSelect > div > div,
        .stTextArea textarea {
            background-color: #FFFFFF !important;
            border: 1px solid #D5DDD6 !important;
            border-radius: 6px !important;
            color: var(--text-main) !important;
            font-size: 0.87rem !important;
        }

        .stTextInput > div > div > input:focus,
        .stNumberInput > div > div > input:focus,
        .stTextArea textarea:focus {
            border-color: var(--accent-primary) !important;
            box-shadow: 0 0 0 2px rgba(60, 128, 101, 0.16) !important;
        }

        label[data-testid="stWidgetLabel"] p {
            font-size: 0.78rem !important;
            font-weight: 500 !important;
            color: var(--text-main) !important;
        }

        /* ===== MAIN AREA BUTTONS ===== */
        .stButton > button,
        .stDownloadButton > button,
        .stFormSubmitButton > button {
            border-radius: 6px !important;
            font-weight: 600 !important;
            font-size: 0.86rem !important;
            padding: 0.52rem 1.05rem !important;
            box-shadow: none !important;
        }

        .stButton > button[kind="primary"],
        .stDownloadButton > button[kind="primary"],
        .stFormSubmitButton > button[kind="primary"] {
            background-color: var(--accent-primary) !important;
            color: #FFFFFF !important;
            border: 1px solid var(--accent-primary) !important;
        }

        .stButton > button[kind="primary"]:hover,
        .stDownloadButton > button[kind="primary"]:hover,
        .stFormSubmitButton > button[kind="primary"]:hover {
            background-color: var(--accent-primary-hover) !important;
            border-color: var(--accent-primary-hover) !important;
        }

        .stButton > button[kind="secondary"],
        .stDownloadButton > button[kind="secondary"] {
            background-color: #FFFFFF !important;
            color: var(--text-main) !important;
            border: 1px solid #D5DDD6 !important;
        }

        .stButton > button[kind="secondary"]:hover,
        .stDownloadButton > button[kind="secondary"]:hover {
            background-color: #EEF2EE !important;
            border-color: var(--accent-primary) !important;
        }

        /* ===== TABS ===== */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.25rem;
            border-bottom: 1px solid var(--border-color);
            margin-bottom: 1rem;
        }

        .stTabs [data-baseweb="tab"] {
            background-color: transparent !important;
            color: var(--text-secondary) !important;
            font-size: 0.85rem !important;
            font-weight: 500 !important;
            padding: 0.55rem 0.95rem !important;
            border: none !important;
            border-bottom: 2px solid transparent !important;
        }

        .stTabs [aria-selected="true"] {
            color: var(--accent-primary) !important;
            border-bottom: 2px solid var(--accent-primary) !important;
            font-weight: 600 !important;
        }

        /* ===== METRICS & DATAFRAMES ===== */
        div[data-testid="stMetric"] {
            background-color: #F9FAF8;
            border: 1px solid var(--border-color);
            border-radius: 6px;
            padding: 0.75rem 0.9rem;
        }

        div[data-testid="stMetric"] [data-testid="stMetricLabel"] p {
            font-size: 0.72rem !important;
            font-weight: 600 !important;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: var(--text-secondary) !important;
        }

        div[data-testid="stMetric"] [data-testid="stMetricValue"] {
            font-family: var(--font-mono) !important;
            font-size: 1.3rem !important;
            color: var(--text-main) !important;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid var(--border-color);
            border-radius: 6px;
            overflow: hidden;
        }

        /* ===== PAGE HEADER ===== */
        .cs-page-header {
            padding-bottom: 0.95rem;
            margin-bottom: 1.35rem;
            border-bottom: 1px solid var(--border-color);
        }

        .cs-page-header h1 {
            margin: 0;
            font-size: 1.55rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: var(--text-main);
            line-height: 1.25;
        }

        .cs-page-header p {
            margin: 0.3rem 0 0 0;
            font-size: 0.9rem;
            color: var(--text-secondary);
            line-height: 1.45;
        }

        /* ===== SUMMARY KPI CARDS ===== */
        .cs-kpi {
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.1rem 1.2rem;
            min-height: 108px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            box-shadow: 0 1px 2px rgba(32, 43, 39, 0.03);
        }

        .cs-kpi-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.45rem;
        }

        .cs-kpi-label {
            font-size: 0.74rem;
            font-weight: 600;
            color: var(--text-secondary);
            letter-spacing: 0.02em;
        }

        .cs-kpi-value {
            font-family: var(--font-mono);
            font-variant-numeric: tabular-nums;
            font-size: 1.55rem;
            font-weight: 600;
            color: var(--text-main);
            letter-spacing: -0.02em;
            line-height: 1.2;
        }

        .cs-kpi-sub {
            font-size: 0.76rem;
            color: var(--text-secondary);
            margin-top: 0.38rem;
        }

        /* ===== RISK BADGES ===== */
        .risk-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.28rem 0.72rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 600;
        }
        .risk-pill.low {
            background-color: var(--risk-low-bg);
            color: var(--risk-low-fg);
            border: 1px solid var(--risk-low-bd);
        }
        .risk-pill.medium {
            background-color: var(--risk-mod-bg);
            color: var(--risk-mod-fg);
            border: 1px solid var(--risk-mod-bd);
        }
        .risk-pill.high {
            background-color: var(--risk-high-bg);
            color: var(--risk-high-fg);
            border: 1px solid var(--risk-high-bd);
        }

        /* ===== INFO & WARNING BANNERS ===== */
        .cs-note {
            background-color: #FFFFFF;
            border: 1px solid var(--border-color);
            border-left: 3px solid var(--accent-primary);
            border-radius: 6px;
            padding: 0.78rem 1rem;
            font-size: 0.84rem;
            color: var(--text-secondary);
            line-height: 1.5;
            margin-bottom: 1.15rem;
        }
        .cs-note strong {
            color: var(--text-main);
        }
        .cs-note.warning {
            border-left-color: #B47B1B;
            background-color: #FDF9EF;
        }

        /* ===== CLEAN KEY-VALUE ROWS ===== */
        .cs-stat-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            padding: 0.54rem 0;
            border-bottom: 1px solid var(--border-color);
            font-size: 0.85rem;
        }
        .cs-stat-row:last-child {
            border-bottom: none;
        }
        .cs-stat-key {
            color: var(--text-secondary);
        }
        .cs-stat-val {
            font-family: var(--font-mono);
            font-weight: 600;
            color: var(--text-main);
            text-align: right;
        }

        .cs-section-heading {
            font-size: 1rem;
            font-weight: 600;
            color: var(--text-main);
            margin: 0 0 0.25rem 0;
        }
        .cs-section-sub {
            font-size: 0.82rem;
            color: var(--text-secondary);
            margin: 0 0 0.85rem 0;
        }

        div[data-testid="stExpander"] {
            background-color: #FFFFFF;
            border: 1px solid var(--border-color);
            border-radius: 6px;
        }

        hr {
            border-color: var(--border-color) !important;
        }

        .lucide-icon {
            vertical-align: middle;
            display: inline-block;
            flex-shrink: 0;
        }

        /* Responsive adjustments */
        @media (max-width: 768px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
                padding-top: 1.2rem;
            }
            .cs-kpi-value {
                font-size: 1.32rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def inject_sidebar_state_css(collapsed: bool) -> None:
    """Dynamically apply expanded (260px) or icon-rail collapsed (72px) sidebar CSS."""
    if collapsed:
        st.markdown(
            """
            <style>
            @media (min-width: 769px) {
                section[data-testid="stSidebar"] {
                    width: 72px !important;
                    min-width: 72px !important;
                    max-width: 72px !important;
                }
                section[data-testid="stSidebar"] > div:first-child {
                    padding-left: 0.55rem !important;
                    padding-right: 0.55rem !important;
                }
                section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
                    gap: 0.3rem !important;
                }
                section[data-testid="stSidebar"] .stButton > button {
                    padding: 0.55rem 0 !important;
                    justify-content: center !important;
                    align-items: center !important;
                    width: 100% !important;
                }
                section[data-testid="stSidebar"] .stButton > button p {
                    display: none !important;
                }
                section[data-testid="stSidebar"] .stButton > button span {
                    margin: 0 !important;
                }
                section[data-testid="stSidebar"] .stButton > button [data-testid="stMarkdownContainer"] {
                    display: none !important;
                }
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <style>
            @media (min-width: 769px) {
                section[data-testid="stSidebar"] {
                    width: 260px !important;
                    min-width: 260px !important;
                    max-width: 260px !important;
                }
            }
            </style>
            """,
            unsafe_allow_html=True,
        )


def render_page_header(title: str, subtitle: str) -> None:
    """Render a clean, minimal page title header."""
    st.markdown(
        f"""
        <div class="cs-page-header">
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(kicker: str, title: str, description: str = "") -> None:
    """Render a clean section kicker + title block (kept for legacy view compatibility)."""
    desc_html = f'<div class="cs-section-sub">{html.escape(description)}</div>' if description else ""
    st.markdown(
        f"""
        <div style="margin: 0.4rem 0 0.7rem 0;">
            <div style="font-size: 0.7rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; color: #3C8065;">{html.escape(kicker)}</div>
            <div class="cs-section-heading" style="font-size: 1.12rem; margin-top: 0.1rem;">{html.escape(title)}</div>
            {desc_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_banner(title: str, message: str, icon_name: str = "Info") -> None:
    """Render a subtle bordered note."""
    st.markdown(
        f"""
        <div class="cs-note">
            <strong>{html.escape(title)}:</strong> {html.escape(message)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_mock_banner(title: str, message: str) -> None:
    """Render a subtle warning banner."""
    st.markdown(
        f"""
        <div class="cs-note warning">
            <strong>{html.escape(title)}:</strong> {html.escape(message)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: str,
    subtext: str,
    icon_name: str = "Activity",
    accent: str = "primary",
) -> None:
    """Render a clean white fintech summary card."""
    color_map = {
        "primary": "#3C8065",
        "emerald": "#3C8065",
        "secondary": "#77817B",
        "amber": "#B47B1B",
        "danger": "#9E2E2E",
        "crimson": "#9E2E2E",
    }
    icon_color = color_map.get(accent, "#3C8065")
    icon_svg = get_icon_svg(icon_name, size=16, color=icon_color)

    st.markdown(
        f"""
        <div class="cs-kpi">
            <div>
                <div class="cs-kpi-top">
                    <span class="cs-kpi-label">{html.escape(label)}</span>
                    {icon_svg}
                </div>
                <div class="cs-kpi-value">{html.escape(value)}</div>
            </div>
            <div class="cs-kpi-sub">{html.escape(subtext)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_stat_rows(rows: list[tuple[str, str]]) -> str:
    """Return HTML markup for clean key-value rows."""
    out = []
    for k, v in rows:
        out.append(
            f'<div class="cs-stat-row">'
            f'<span class="cs-stat-key">{html.escape(str(k))}</span>'
            f'<span class="cs-stat-val">{html.escape(str(v))}</span>'
            f"</div>"
        )
    return "".join(out)
