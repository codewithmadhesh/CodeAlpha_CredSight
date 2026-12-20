"""Distinctive NOVA Financial Intelligence UI components for CredSight AI.

Modular, data-grounded components with zero fabricated statistics:
- Top Navigation Bar (NOVA brand lockup + compact 5-route strip + live telemetry pill)
- Animated Financial Hero Visual (SVG curves driven by actual held-out ROC & dataset ratios)
- Financial Risk Radar Normalization Helpers (0-100 risk exposure scores from real features)
- Credit Intelligence Timeline (actual SQLite prediction_history.db audit records)
- Risk Breakdown Panel (exact SHAP / linear log-odds additive driver bars)
- Dataset Health Monitor (radial SVG score ring + live schema/quality checks)
"""

from __future__ import annotations

import html
from typing import Any

import numpy as np
import pandas as pd
import streamlit as st

from src.icons import get_icon_svg
from src.views.data_quality import compute_data_health_score

NAV_ITEMS: list[str] = [
    "Overview",
    "Credit Assessment",
    "Model Intelligence",
    "Data Explorer",
    "About",
]


def navigate_to(page: str) -> None:
    """Update active NOVA page route in session state."""
    st.session_state["credsight_nav"] = page


def render_top_navbar(
    active_page: str,
    model_trained: bool,
    champ_name: str = "Gradient Boosting",
) -> None:
    """Render compact horizontal NOVA navigation bar."""
    st.markdown('<div class="nv-topbar-wrap">', unsafe_allow_html=True)
    brand_col, nav_col, status_col = st.columns([1.45, 3.85, 1.15], vertical_alignment="center")

    with brand_col:
        st.markdown('<div class="nv-brand-btn-wrap">', unsafe_allow_html=True)
        b_icon, b_btn = st.columns([0.28, 1.0], vertical_alignment="center")
        with b_icon:
            st.markdown(
                """
                <div class="nv-brand-glyph">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
                        <path d="M4 18L10 6L14 14L20 6" stroke="#34D399" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
                        <circle cx="20" cy="6" r="2.2" fill="#F3EFE6"/>
                    </svg>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with b_btn:
            st.button(
                "NOVA",
                key="nv_brand_home",
                on_click=navigate_to,
                args=("Landing",),
                help="Return to CredSight AI · NOVA Landing Page",
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with nav_col:
        st.markdown('<div class="nv-nav-strip">', unsafe_allow_html=True)
        cols = st.columns(len(NAV_ITEMS))
        for col, label in zip(cols, NAV_ITEMS):
            with col:
                is_active = active_page == label
                st.button(
                    label,
                    key=f"nv_nav_{label}",
                    type="primary" if is_active else "secondary",
                    on_click=navigate_to,
                    args=(label,),
                    width="stretch",
                )
        st.markdown("</div>", unsafe_allow_html=True)

    with status_col:
        if model_trained:
            short_name = champ_name.replace("Gradient Boosting", "GB Engine").replace("Random Forest", "RF Engine")
            pill_html = (
                f'<div style="display:flex; justify-content:flex-end;">'
                f'<span class="nv-status-pill">'
                f'<span class="nv-pulse-dot"></span>'
                f'<span>{html.escape(short_name)} &middot; Live</span>'
                f'</span></div>'
            )
        else:
            pill_html = (
                '<div style="display:flex; justify-content:flex-end;">'
                '<span class="nv-status-pill warn">'
                '<span class="nv-pulse-dot warn"></span>'
                '<span>Training Needed</span>'
                '</span></div>'
            )
        st.markdown(pill_html, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


def _curve_to_svg_polyline(xs: list[float], ys: list[float], w: int = 380, h: int = 152, pad: int = 12) -> str:
    """Convert normalized [0,1] curve coordinates to an SVG path string."""
    if not xs or not ys or len(xs) != len(ys):
        return f"M {pad} {h - pad} L {w - pad} {pad}"
    pts = []
    for x, y in zip(xs, ys):
        px = pad + float(np.clip(x, 0.0, 1.0)) * (w - 2 * pad)
        py = (h - pad) - float(np.clip(y, 0.0, 1.0)) * (h - 2 * pad)
        pts.append(f"{px:.1f},{py:.1f}")
    return "M " + " L ".join(pts)


def render_hero_financial_visual(
    artifacts: dict[str, Any],
    champ_row: dict[str, Any] | None,
    meta: dict[str, Any],
) -> None:
    """Render animated pure-SVG financial risk visual driven strictly by real ROC & UCI metrics."""
    champ_name = artifacts.get("champion_model", "Gradient Boosting")
    roc_curves = artifacts.get("roc_curves", {})
    gb_curve = roc_curves.get(champ_name) or next(iter(roc_curves.values()), None)
    lr_curve = roc_curves.get("Logistic Regression")

    gb_path = _curve_to_svg_polyline(gb_curve["fpr"], gb_curve["tpr"]) if gb_curve else "M 12 140 Q 95 36 368 12"
    lr_path = _curve_to_svg_polyline(lr_curve["fpr"], lr_curve["tpr"]) if lr_curve else "M 12 140 Q 130 62 368 12"
    gb_area = f"{gb_path} L 368,140 L 12,140 Z"

    auc_val = f"{champ_row['ROC-AUC']:.4f}" if champ_row else "—"
    acc_val = f"{champ_row['Accuracy']:.1%}" if champ_row else "—"
    pr_val = f"{champ_row['PR-AUC']:.4f}" if champ_row else "—"
    records_val = f"{int(meta.get('total_records', 30000)):,}"
    def_rate = float(meta.get("default_rate_pct", 22.12))
    non_def_rate = 100.0 - def_rate

    # Bar widths strictly proportional to real class shares
    bar_ok_w = f"{non_def_rate:.1f}%"
    bar_df_w = f"{def_rate:.1f}%"

    st.markdown(
        f"""
        <div class="nv-hero-panel">
            <div class="nv-sweep"></div>
            <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:0.85rem;">
                <div>
                    <div style="font-family:var(--font-mono); font-size:0.64rem; letter-spacing:0.12em; text-transform:uppercase; color:#7C776E;">
                        Live Signal Telemetry &middot; Held-Out Test Split
                    </div>
                    <div style="font-family:var(--font-display); font-size:1.02rem; font-weight:600; color:#F3EFE6; margin-top:0.15rem;">
                        {html.escape(champ_name)} ROC Envelope
                    </div>
                </div>
                <span class="nv-pill live">
                    <span class="nv-pulse-dot" style="width:6px;height:6px;"></span>
                    <span>AUC {auc_val}</span>
                </span>
            </div>

            <svg viewBox="0 0 380 154" width="100%" style="display:block; overflow:visible;">
                <defs>
                    <linearGradient id="novaAreaGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0%" stop-color="#10B981" stop-opacity="0.28"/>
                        <stop offset="100%" stop-color="#10B981" stop-opacity="0.0"/>
                    </linearGradient>
                </defs>
                <!-- Subtle calibration grid -->
                <line x1="12" y1="12" x2="368" y2="12" stroke="rgba(243,239,230,0.06)" stroke-width="1"/>
                <line x1="12" y1="54" x2="368" y2="54" stroke="rgba(243,239,230,0.06)" stroke-width="1"/>
                <line x1="12" y1="97" x2="368" y2="97" stroke="rgba(243,239,230,0.06)" stroke-width="1"/>
                <line x1="12" y1="140" x2="368" y2="140" stroke="rgba(243,239,230,0.12)" stroke-width="1"/>
                <!-- Random baseline diagonal -->
                <line x1="12" y1="140" x2="368" y2="12" stroke="rgba(243,239,230,0.16)" stroke-width="1" stroke-dasharray="4 5"/>
                <!-- Champion ROC Area Fill -->
                <path d="{gb_area}" fill="url(#novaAreaGrad)"/>
                <!-- Baseline Logistic Regression ROC -->
                <path d="{lr_path}" fill="none" stroke="rgba(180,174,162,0.48)" stroke-width="1.5" stroke-dasharray="3 3" class="nv-draw-path-delayed"/>
                <!-- Champion ROC Animated Path -->
                <path d="{gb_path}" fill="none" stroke="#34D399" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" class="nv-draw-path"/>
                <!-- Endpoint Signal Nodes -->
                <circle cx="12" cy="140" r="3.2" fill="#B4AEA2"/>
                <circle cx="368" cy="12" r="4" fill="#34D399" stroke="#0D0E0D" stroke-width="1.5"/>
                <text x="14" y="151" fill="#7C776E" font-family="JetBrains Mono, monospace" font-size="8.5">FPR 0.0</text>
                <text x="326" y="151" fill="#7C776E" font-family="JetBrains Mono, monospace" font-size="8.5">FPR 1.0</text>
            </svg>

            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:0.65rem; margin-top:0.95rem; padding-top:0.9rem; border-top:1px solid rgba(243,239,230,0.08);">
                <div>
                    <div style="font-family:var(--font-mono); font-size:0.62rem; letter-spacing:0.08em; text-transform:uppercase; color:#7C776E;">Accuracy</div>
                    <div style="font-family:var(--font-mono); font-size:1.12rem; font-weight:600; color:#F3EFE6; margin-top:0.15rem;">{acc_val}</div>
                </div>
                <div>
                    <div style="font-family:var(--font-mono); font-size:0.62rem; letter-spacing:0.08em; text-transform:uppercase; color:#7C776E;">PR-AUC</div>
                    <div style="font-family:var(--font-mono); font-size:1.12rem; font-weight:600; color:#34D399; margin-top:0.15rem;">{pr_val}</div>
                </div>
                <div>
                    <div style="font-family:var(--font-mono); font-size:0.62rem; letter-spacing:0.08em; text-transform:uppercase; color:#7C776E;">Records</div>
                    <div style="font-family:var(--font-mono); font-size:1.12rem; font-weight:600; color:#F3EFE6; margin-top:0.15rem;">{records_val}</div>
                </div>
            </div>

            <div style="margin-top:0.85rem;">
                <div style="display:flex; justify-content:space-between; font-family:var(--font-mono); font-size:0.64rem; color:#B4AEA2; margin-bottom:0.32rem;">
                    <span>Non-Default &middot; {non_def_rate:.1f}%</span>
                    <span>Default &middot; {def_rate:.1f}%</span>
                </div>
                <div style="display:flex; height:6px; border-radius:999px; overflow:hidden; gap:2px; background:rgba(243,239,230,0.05);">
                    <div style="width:{bar_ok_w}; background:linear-gradient(90deg,#059669,#34D399); border-radius:999px;"></div>
                    <div style="width:{bar_df_w}; background:#E25563; border-radius:999px;"></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def compute_normalized_radar_profile(row_eng: pd.Series | dict[str, Any]) -> list[float]:
    """Compute 6 normalized 0-100 risk exposure scores strictly from engineered UCI features.

    Dimensions:
    1. Credit Utilization (bill_amt1 / limit_bal, scaled 0..100%)
    2. Recent Delay (pay_1 shifted from [-2, 4+] -> [0, 100])
    3. Peak Delay (max_delay across 6 months mapped [-2, 4+] -> [0, 100])
    4. Payment Gap (1 - clipped pay_to_bill_ratio)
    5. Balance Load (avg_bill_amt / limit_bal, scaled 0..100%)
    6. Limit Pressure (inverse credit limit capacity relative to 500k NT$)
    """
    limit_bal = max(float(row_eng.get("limit_bal", 100000.0)), 1.0)
    util_pct = float(row_eng.get("credit_util_proxy", 0.0)) * 100.0
    pay_1 = float(row_eng.get("pay_1", 0.0))
    max_delay = float(row_eng.get("max_delay", 0.0))
    pay_to_bill = float(row_eng.get("pay_to_bill_ratio", 0.0))
    avg_bill = float(row_eng.get("avg_bill_amt", 0.0))

    d_util = float(np.clip(util_pct, 0.0, 100.0))
    d_recent = float(np.clip(((pay_1 + 2.0) / 6.0) * 100.0, 0.0, 100.0))
    d_peak = float(np.clip(((max_delay + 2.0) / 6.0) * 100.0, 0.0, 100.0))
    d_gap = float(np.clip((1.0 - min(pay_to_bill, 1.0)) * 100.0, 0.0, 100.0))
    d_load = float(np.clip((avg_bill / limit_bal) * 100.0, 0.0, 100.0))
    d_limit = float(np.clip((1.0 - min(limit_bal, 500000.0) / 500000.0) * 100.0, 0.0, 100.0))
    return [d_util, d_recent, d_peak, d_gap, d_load, d_limit]


def compute_cohort_radar_profiles(eng_df: pd.DataFrame) -> dict[str, list[float]]:
    """Return Non-Default vs Default average Financial Risk Radar profiles from real data."""
    profiles: dict[str, list[float]] = {}
    for label, flag in [("Non-Default Avg", 0), ("Default Avg", 1)]:
        sub = eng_df[eng_df["default"] == flag]
        if sub.empty:
            continue
        limit_mean = max(float(sub["limit_bal"].mean()), 1.0)
        d_util = float(np.clip(sub["credit_util_proxy"].mean() * 100.0, 0.0, 100.0))
        d_recent = float(np.clip(((sub["pay_1"].mean() + 2.0) / 6.0) * 100.0, 0.0, 100.0))
        d_peak = float(np.clip(((sub["max_delay"].mean() + 2.0) / 6.0) * 100.0, 0.0, 100.0))
        d_gap = float(np.clip((1.0 - min(float(sub["pay_to_bill_ratio"].median()), 1.0)) * 100.0, 0.0, 100.0))
        d_load = float(np.clip((float(sub["avg_bill_amt"].mean()) / limit_mean) * 100.0, 0.0, 100.0))
        d_limit = float(np.clip((1.0 - min(limit_mean, 500000.0) / 500000.0) * 100.0, 0.0, 100.0))
        profiles[label] = [d_util, d_recent, d_peak, d_gap, d_load, d_limit]
    return profiles


def render_intelligence_timeline(history_df: pd.DataFrame, max_items: int = 8) -> None:
    """Render the Credit Intelligence Timeline from real SQLite prediction history records."""
    if history_df is None or history_df.empty:
        st.markdown(
            """
            <div style="text-align:center; padding:2.2rem 1rem; color:#7C776E; font-size:0.83rem;">
                No logged assessments found in <code>prediction_history.db</code> yet.<br/>
                Run a prediction in <strong style="color:#F3EFE6;">Credit Assessment</strong> to populate this timeline.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    rows = history_df.head(max_items).to_dict(orient="records")
    items_html = []
    for i, r in enumerate(rows):
        tier = str(r.get("risk_tier", "Low Risk"))
        cls = "high" if "High" in tier else ("medium" if "Moderate" in tier or "Medium" in tier else "low")
        line_html = '<div class="nv-tl-line"></div>' if i < len(rows) - 1 else ""
        pred_id = html.escape(str(r.get("prediction_id", "PRED")))
        cust_id = html.escape(str(r.get("customer_id", "CUS")))
        ts = html.escape(str(r.get("timestamp", "")))
        model = html.escape(str(r.get("model_name", "Model")))
        prob = float(r.get("probability", 0.0))
        score = int(r.get("credit_score", 0))
        decision = html.escape(str(r.get("decision", "")))

        items_html.append(
            f"""
            <div class="nv-tl-item">
                <div class="nv-tl-rail">
                    <div class="nv-tl-dot {cls}"></div>
                    {line_html}
                </div>
                <div class="nv-tl-body">
                    <div class="nv-tl-top">
                        <span class="nv-tl-id">{cust_id} <span style="color:#7C776E;font-weight:400;">&middot; {pred_id}</span></span>
                        <span class="nv-tl-time">{ts}</span>
                    </div>
                    <div class="nv-tl-meta">
                        <span class="nv-mono" style="color:#F3EFE6;">{prob:.2f}%</span> risk &middot;
                        Score <span class="nv-mono" style="color:#F3EFE6;">{score}</span> &middot;
                        {model} &middot;
                        <span style="color:{'#34D399' if cls == 'low' else ('#F0C267' if cls == 'medium' else '#F2818D')};">{decision}</span>
                    </div>
                </div>
            </div>
            """
        )

    st.markdown(f'<div class="nv-timeline">{"".join(items_html)}</div>', unsafe_allow_html=True)


def render_risk_breakdown_panel(explanation: dict[str, Any] | None, max_items: int = 8) -> None:
    """Render the structured Risk Breakdown Panel from exact SHAP / linear attributions."""
    if not explanation or not explanation.get("contributions"):
        st.caption("Feature attribution breakdown is unavailable for this model.")
        return

    contribs = explanation["contributions"][:max_items]
    space = explanation.get("space", "log_odds")
    method = html.escape(str(explanation.get("method", "Attribution")))
    max_abs = max((abs(float(c.get("impact", 0.0))) for c in contribs), default=1e-6) or 1e-6

    fmt_val = (
        (lambda x: f"{x * 100:+.2f} pp")
        if space == "probability"
        else (lambda x: f"{x:+.4f} log-odds")
    )

    if space == "probability":
        recon = f"{explanation['base_value']*100:.1f}% baseline → {explanation['output_value']*100:.1f}% P(default)"
    else:
        recon = f"{explanation['base_value']:.3f} base → {explanation['output_value']:.3f} margin ({explanation['predicted_prob']*100:.1f}% prob)"

    bars_html = []
    for c in contribs:
        impact = float(c.get("impact", 0.0))
        width_pct = max(4.0, min(100.0, (abs(impact) / max_abs) * 100.0))
        cls = "risk" if impact > 0 else "safe"
        val_color = "#F2818D" if impact > 0 else "#34D399"
        name = html.escape(str(c.get("display_name") or c.get("feature", "")))
        raw_val = c.get("value")
        val_hint = f" <span style='color:#7C776E;font-family:var(--font-mono);font-size:0.7rem;'>({raw_val})</span>" if raw_val is not None else ""
        bars_html.append(
            f"""
            <div class="nv-bd-row">
                <div class="nv-bd-head">
                    <span class="nv-bd-name">{name}{val_hint}</span>
                    <span class="nv-bd-val" style="color:{val_color};">{fmt_val(impact)}</span>
                </div>
                <div class="nv-bd-track">
                    <div class="nv-bd-fill {cls}" style="width:{width_pct:.1f}%;"></div>
                </div>
            </div>
            """
        )

    st.markdown(
        f"""
        <div style="margin-bottom:0.85rem; padding-bottom:0.65rem; border-bottom:1px solid rgba(243,239,230,0.08);">
            <div style="font-family:var(--font-mono); font-size:0.65rem; letter-spacing:0.1em; text-transform:uppercase; color:#7C776E;">
                Risk Breakdown Panel &middot; {method}
            </div>
            <div style="font-size:0.8rem; color:#B4AEA2; margin-top:0.2rem;">
                Reconciliation: <span class="nv-mono" style="color:#F3EFE6;">{html.escape(recon)}</span>
            </div>
        </div>
        {"".join(bars_html)}
        <div style="display:flex; gap:1.2rem; margin-top:0.6rem; font-size:0.72rem; color:#7C776E;">
            <span><span style="color:#E25563;">&#9679;</span> Increases default risk</span>
            <span><span style="color:#10B981;">&#9679;</span> Reduces default risk</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_dataset_health_monitor(df: pd.DataFrame, meta: dict[str, Any]) -> None:
    """Render the Dataset Health Monitor with radial SVG score ring & live quality checks."""
    score, deductions = compute_data_health_score(df)
    radius = 44
    circ = 2.0 * np.pi * radius
    offset = circ * (1.0 - score / 100.0)
    ring_color = "#10B981" if score >= 80 else ("#E5A93C" if score >= 60 else "#E25563")

    missing_total = int(df.isna().sum().sum())
    dup_total = int(df.duplicated().sum())
    default_pct = float(df["default"].mean() * 100.0) if "default" in df.columns else 0.0
    total_cells = int(df.shape[0] * df.shape[1])
    completeness_pct = ((total_cells - missing_total) / max(total_cells, 1)) * 100.0

    deduction_html = ""
    if deductions:
        ded_items = "".join(
            f"<div style='font-size:0.76rem; color:#B4AEA2; margin-top:0.24rem;'>&bull; {html.escape(d)}</div>"
            for d in deductions
        )
        deduction_html = f"<div style='margin-top:0.85rem; padding-top:0.75rem; border-top:1px solid rgba(243,239,230,0.08);'><div style='font-size:0.72rem; font-weight:600; color:#F0C267; margin-bottom:0.2rem;'>Active Deductions</div>{ded_items}</div>"

    st.markdown(
        f"""
        <div style="display:flex; flex-wrap:wrap; align-items:center; gap:1.5rem;">
            <div style="position:relative; width:112px; height:112px; flex-shrink:0;">
                <svg viewBox="0 0 112 112" width="112" height="112" style="transform:rotate(-90deg);">
                    <circle cx="56" cy="56" r="{radius}" fill="none" stroke="rgba(243,239,230,0.07)" stroke-width="9"/>
                    <circle cx="56" cy="56" r="{radius}" fill="none" stroke="{ring_color}" stroke-width="9"
                            stroke-linecap="round" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{offset:.1f}"/>
                </svg>
                <div style="position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center;">
                    <span style="font-family:var(--font-mono); font-size:1.5rem; font-weight:700; color:#F3EFE6; line-height:1;">{score}</span>
                    <span style="font-family:var(--font-mono); font-size:0.62rem; color:#7C776E; margin-top:0.15rem;">/ 100</span>
                </div>
            </div>
            <div style="flex:1; min-width:220px;">
                <div style="font-family:var(--font-mono); font-size:0.65rem; letter-spacing:0.12em; text-transform:uppercase; color:#34D399;">
                    Dataset Health Monitor
                </div>
                <div style="font-family:var(--font-display); font-size:1.08rem; font-weight:600; color:#F3EFE6; margin-top:0.15rem;">
                    {html.escape(str(meta.get('dataset_name', 'UCI Credit Card Clients')))}
                </div>
                <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(120px, 1fr)); gap:0.75rem; margin-top:0.8rem;">
                    <div>
                        <div style="font-size:0.68rem; color:#7C776E; text-transform:uppercase; letter-spacing:0.06em;">Completeness</div>
                        <div class="nv-mono" style="font-size:0.92rem; font-weight:600; color:#34D399;">{completeness_pct:.2f}%</div>
                    </div>
                    <div>
                        <div style="font-size:0.68rem; color:#7C776E; text-transform:uppercase; letter-spacing:0.06em;">Missing Cells</div>
                        <div class="nv-mono" style="font-size:0.92rem; font-weight:600; color:#F3EFE6;">{missing_total:,}</div>
                    </div>
                    <div>
                        <div style="font-size:0.68rem; color:#7C776E; text-transform:uppercase; letter-spacing:0.06em;">Duplicates</div>
                        <div class="nv-mono" style="font-size:0.92rem; font-weight:600; color:#F0C267;">{dup_total:,}</div>
                    </div>
                    <div>
                        <div style="font-size:0.68rem; color:#7C776E; text-transform:uppercase; letter-spacing:0.06em;">Default Share</div>
                        <div class="nv-mono" style="font-size:0.92rem; font-weight:600; color:#F2818D;">{default_pct:.2f}%</div>
                    </div>
                </div>
            </div>
        </div>
        {deduction_html}
        """,
        unsafe_allow_html=True,
    )
