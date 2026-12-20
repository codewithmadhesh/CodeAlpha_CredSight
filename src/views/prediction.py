"""Credit Assessment Page — Clean, aligned underwriting form powered by real ML models."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data_loader import FEATURE_COLUMNS
from src.explainability import build_contribution_waterfall_chart
from src.predict import is_model_trained, predict_single_applicant
from src.services import (
    get_available_model_names,
    get_cached_metrics,
    get_cached_model,
)
from src.styles import render_info_banner, render_mock_banner, render_stat_rows

STATUS_OPTIONS: dict[int, str] = {
    -2: "No consumption (-2)",
    -1: "Paid in full (-1)",
    0: "Revolving credit (0)",
    1: "1 month delay (1)",
    2: "2 months delay (2)",
    3: "3 months delay (3)",
    4: "4 months delay (4)",
    5: "5 months delay (5)",
    6: "6 months delay (6)",
    7: "7 months delay (7)",
    8: "8 months delay (8)",
}

PRESET_PROFILES: dict[str, dict[str, float | int]] = {
    "Low Risk": {
        "limit_bal": 300000.0, "age": 38, "sex": 2, "education": 1, "marriage": 1,
        "pay_1": -1, "pay_2": -1, "pay_3": -1, "pay_4": -1, "pay_5": -1, "pay_6": -1,
        "bill_amt1": 18000.0, "bill_amt2": 15000.0, "bill_amt3": 14000.0,
        "bill_amt4": 12000.0, "bill_amt5": 11000.0, "bill_amt6": 10000.0,
        "pay_amt1": 18000.0, "pay_amt2": 15000.0, "pay_amt3": 14000.0,
        "pay_amt4": 12000.0, "pay_amt5": 11000.0, "pay_amt6": 10000.0,
    },
    "Moderate Risk": {
        "limit_bal": 140000.0, "age": 34, "sex": 1, "education": 2, "marriage": 2,
        "pay_1": 0, "pay_2": 0, "pay_3": 0, "pay_4": 0, "pay_5": 0, "pay_6": 0,
        "bill_amt1": 65000.0, "bill_amt2": 62000.0, "bill_amt3": 58000.0,
        "bill_amt4": 54000.0, "bill_amt5": 50000.0, "bill_amt6": 46000.0,
        "pay_amt1": 3500.0, "pay_amt2": 3200.0, "pay_amt3": 3000.0,
        "pay_amt4": 2800.0, "pay_amt5": 2500.0, "pay_amt6": 2500.0,
    },
    "High Risk": {
        "limit_bal": 50000.0, "age": 27, "sex": 1, "education": 3, "marriage": 2,
        "pay_1": 2, "pay_2": 2, "pay_3": 1, "pay_4": 0, "pay_5": 0, "pay_6": 0,
        "bill_amt1": 48000.0, "bill_amt2": 46000.0, "bill_amt3": 44000.0,
        "bill_amt4": 42000.0, "bill_amt5": 40000.0, "bill_amt6": 38000.0,
        "pay_amt1": 1500.0, "pay_amt2": 1200.0, "pay_amt3": 1000.0,
        "pay_amt4": 1000.0, "pay_amt5": 1000.0, "pay_amt6": 1000.0,
    },
}


def _apply_preset(values: dict[str, float | int]) -> None:
    for k, v in values.items():
        st.session_state[f"assess_{k}"] = v


def _init_defaults() -> None:
    defaults = PRESET_PROFILES["Moderate Risk"]
    for k, v in defaults.items():
        if f"assess_{k}" not in st.session_state:
            st.session_state[f"assess_{k}"] = v


def render_prediction_page() -> None:
    """Render the clean, minimal Credit Assessment form and results panel."""
    if not is_model_trained():
        render_mock_banner(
            "Model Not Trained",
            "No trained pipeline found in models/. Run `python train_model.py` to train the models.",
        )
        return

    artifacts = get_cached_metrics() or {}
    champ_model = artifacts.get("champion_model", "Gradient Boosting")
    model_names = get_available_model_names(artifacts) or [champ_model]
    default_idx = model_names.index(champ_model) if champ_model in model_names else 0
    _init_defaults()

    render_info_banner(
        "Model Input Schema",
        "Fields reflect the exact 23 attributes expected by the trained UCI Credit Card (ID: 350) model. "
        "Because the dataset does not record annual income, Credit Limit (limit_bal) represents capacity and Bill Statements represent outstanding debt (NT$).",
    )

    # Top row: model selector + simple preset buttons
    c_mod, c_p1, c_p2, c_p3 = st.columns([2, 1, 1, 1], vertical_alignment="bottom")
    with c_mod:
        selected_model = st.selectbox(
            "Scoring Model",
            options=model_names,
            index=default_idx,
            key="assess_model_selector",
        )
    with c_p1:
        if st.button("Low Risk Sample", key="preset_low", width="stretch"):
            _apply_preset(PRESET_PROFILES["Low Risk"])
            st.rerun()
    with c_p2:
        if st.button("Moderate Sample", key="preset_mod", width="stretch"):
            _apply_preset(PRESET_PROFILES["Moderate Risk"])
            st.rerun()
    with c_p3:
        if st.button("High Risk Sample", key="preset_high", width="stretch"):
            _apply_preset(PRESET_PROFILES["High Risk"])
            st.rerun()

    st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)

    # Main clean form
    with st.form("credit_assessment_form"):
        st.markdown('<div class="cs-section-heading">Financial &amp; Credit Attributes</div>', unsafe_allow_html=True)
        st.markdown('<div class="cs-section-sub">All monetary amounts are entered in New Taiwan Dollars (NT$).</div>', unsafe_allow_html=True)

        f1, f2, f3 = st.columns(3)
        with f1:
            customer_id = st.text_input("Applicant Reference ID", value="CUS-APPLICANT", max_chars=32)
            limit_bal = st.number_input(
                "Credit Limit (Capacity, NT$)",
                min_value=10000.0,
                max_value=2000000.0,
                value=float(st.session_state["assess_limit_bal"]),
                step=10000.0,
            )
        with f2:
            age = st.number_input(
                "Age (Years)",
                min_value=18,
                max_value=95,
                value=int(st.session_state["assess_age"]),
                step=1,
            )
            sex_val = int(st.session_state["assess_sex"])
            sex = st.selectbox(
                "Gender",
                options=[1, 2],
                index=0 if sex_val == 1 else 1,
                format_func=lambda x: "Male (1)" if x == 1 else "Female (2)",
            )
        with f3:
            edu_opts = [1, 2, 3, 4, 5, 6, 0]
            edu_labels = {
                1: "Graduate School", 2: "University", 3: "High School",
                4: "Others", 5: "Unknown (5)", 6: "Unknown (6)", 0: "Unspecified (0)",
            }
            edu_cur = int(st.session_state["assess_education"])
            education = st.selectbox(
                "Education",
                options=edu_opts,
                index=edu_opts.index(edu_cur) if edu_cur in edu_opts else 1,
                format_func=lambda x: edu_labels[x],
            )
            mar_opts = [1, 2, 3, 0]
            mar_labels = {1: "Married", 2: "Single", 3: "Others", 0: "Unspecified (0)"}
            mar_cur = int(st.session_state["assess_marriage"])
            marriage = st.selectbox(
                "Marital Status",
                options=mar_opts,
                index=mar_opts.index(mar_cur) if mar_cur in mar_opts else 1,
                format_func=lambda x: mar_labels[x],
            )

        st.markdown("---")
        st.markdown('<div class="cs-section-heading">Payment History (6 Months)</div>', unsafe_allow_html=True)
        st.markdown('<div class="cs-section-sub">Repayment status from September (most recent) back to April.</div>', unsafe_allow_html=True)

        status_keys = list(STATUS_OPTIONS.keys())
        p1, p2, p3 = st.columns(3)
        with p1:
            pay_1 = st.selectbox("September (pay_1)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_1"])))), format_func=lambda x: STATUS_OPTIONS[x])
            pay_4 = st.selectbox("June (pay_4)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_4"])))), format_func=lambda x: STATUS_OPTIONS[x])
        with p2:
            pay_2 = st.selectbox("August (pay_2)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_2"])))), format_func=lambda x: STATUS_OPTIONS[x])
            pay_5 = st.selectbox("May (pay_5)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_5"])))), format_func=lambda x: STATUS_OPTIONS[x])
        with p3:
            pay_3 = st.selectbox("July (pay_3)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_3"])))), format_func=lambda x: STATUS_OPTIONS[x])
            pay_6 = st.selectbox("April (pay_6)", status_keys, index=status_keys.index(max(-2, min(8, int(st.session_state["assess_pay_6"])))), format_func=lambda x: STATUS_OPTIONS[x])

        st.markdown("---")
        st.markdown('<div class="cs-section-heading">Outstanding Debt (Statements) &amp; Payments Made</div>', unsafe_allow_html=True)
        st.markdown('<div class="cs-section-sub">6-month billed statement balances and previous payments (NT$).</div>', unsafe_allow_html=True)

        d1, d2 = st.columns(2)
        with d1:
            bill_amt1 = st.number_input("Outstanding Bill — Sep (bill_amt1)", value=float(st.session_state["assess_bill_amt1"]), step=2000.0)
            bill_amt2 = st.number_input("Outstanding Bill — Aug (bill_amt2)", value=float(st.session_state["assess_bill_amt2"]), step=2000.0)
            bill_amt3 = st.number_input("Outstanding Bill — Jul (bill_amt3)", value=float(st.session_state["assess_bill_amt3"]), step=2000.0)
            bill_amt4 = st.number_input("Outstanding Bill — Jun (bill_amt4)", value=float(st.session_state["assess_bill_amt4"]), step=2000.0)
            bill_amt5 = st.number_input("Outstanding Bill — May (bill_amt5)", value=float(st.session_state["assess_bill_amt5"]), step=2000.0)
            bill_amt6 = st.number_input("Outstanding Bill — Apr (bill_amt6)", value=float(st.session_state["assess_bill_amt6"]), step=2000.0)
        with d2:
            pay_amt1 = st.number_input("Previous Payment — Sep (pay_amt1)", min_value=0.0, value=float(st.session_state["assess_pay_amt1"]), step=1000.0)
            pay_amt2 = st.number_input("Previous Payment — Aug (pay_amt2)", min_value=0.0, value=float(st.session_state["assess_pay_amt2"]), step=1000.0)
            pay_amt3 = st.number_input("Previous Payment — Jul (pay_amt3)", min_value=0.0, value=float(st.session_state["assess_pay_amt3"]), step=1000.0)
            pay_amt4 = st.number_input("Previous Payment — Jun (pay_amt4)", min_value=0.0, value=float(st.session_state["assess_pay_amt4"]), step=1000.0)
            pay_amt5 = st.number_input("Previous Payment — May (pay_amt5)", min_value=0.0, value=float(st.session_state["assess_pay_amt5"]), step=1000.0)
            pay_amt6 = st.number_input("Previous Payment — Apr (pay_amt6)", min_value=0.0, value=float(st.session_state["assess_pay_amt6"]), step=1000.0)

        st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)
        b_thresh, b_btn = st.columns([1.2, 1.8], vertical_alignment="bottom")
        with b_thresh:
            threshold = st.slider(
                "Risk Cutoff Threshold (τ)",
                min_value=0.15,
                max_value=0.85,
                value=0.50,
                step=0.05,
                help="Predicted default probability ≥ τ is classified as High Risk.",
            )
        with b_btn:
            submitted = st.form_submit_button("Predict Credit Risk", type="primary", width="stretch")

    if submitted:
        applicant_dict = {
            "customer_id": customer_id.strip() or "CUS-APPLICANT",
            "limit_bal": float(limit_bal),
            "sex": int(sex),
            "education": int(education),
            "marriage": int(marriage),
            "age": int(age),
            "pay_1": int(pay_1), "pay_2": int(pay_2), "pay_3": int(pay_3),
            "pay_4": int(pay_4), "pay_5": int(pay_5), "pay_6": int(pay_6),
            "bill_amt1": float(bill_amt1), "bill_amt2": float(bill_amt2), "bill_amt3": float(bill_amt3),
            "bill_amt4": float(bill_amt4), "bill_amt5": float(bill_amt5), "bill_amt6": float(bill_amt6),
            "pay_amt1": float(pay_amt1), "pay_amt2": float(pay_amt2), "pay_amt3": float(pay_amt3),
            "pay_amt4": float(pay_amt4), "pay_amt5": float(pay_amt5), "pay_amt6": float(pay_amt6),
        }
        if applicant_dict["limit_bal"] <= 0:
            st.error("Credit Limit must be greater than NT$ 0.")
        else:
            for col in FEATURE_COLUMNS:
                st.session_state[f"assess_{col}"] = applicant_dict[col]
            with st.spinner(f"Running {selected_model} prediction pipeline..."):
                try:
                    pipe = get_cached_model(selected_model)
                    result = predict_single_applicant(
                        applicant_dict,
                        threshold=threshold,
                        model_name=selected_model,
                        log_to_history=True,
                        pipeline=pipe,
                    )
                    st.session_state["uci_prediction"] = result
                    st.session_state["uci_last_applicant"] = applicant_dict
                except Exception as e:
                    st.error(f"Prediction failed: {e}")

    # ===== PREDICTION RESULTS =====
    pred = st.session_state.get("uci_prediction")
    if pred:
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        tier = pred["risk_tier"]
        badge_cls = pred["badge_class"]
        eng = pred.get("engineered_metrics", {})

        with st.container(border=True):
            h_left, h_right = st.columns([2, 1], vertical_alignment="center")
            with h_left:
                st.markdown(
                    f"""
                    <div style="font-size: 1.1rem; font-weight: 600; color: #202B27;">
                        Prediction Result
                    </div>
                    <div style="font-size: 0.82rem; color: #77817B; margin-top: 0.12rem;">
                        Model: {pred['model_used']} &middot; Record ID: {pred.get('prediction_id') or 'Live'}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with h_right:
                st.markdown(
                    f'<div style="text-align: right;"><span class="risk-pill {badge_cls}">{tier}</span></div>',
                    unsafe_allow_html=True,
                )

            st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Default Probability", f"{pred['default_probability']:.2f}%")
            m2.metric("Creditworthiness", f"{pred['creditworthiness_probability']:.2f}%")
            m3.metric("Credit Score Proxy", f"{pred['credit_score']} / 850")
            m4.metric("Decision Cutoff (τ)", f"{pred['threshold_used']:.2f}")

        r_left, r_right = st.columns([1, 1.35], gap="medium")
        with r_left:
            with st.container(border=True):
                st.markdown('<div class="cs-section-heading">Supporting Information</div>', unsafe_allow_html=True)
                st.markdown(
                    render_stat_rows(
                        [
                            ("Credit Utilisation Proxy", f"{eng.get('credit_util_pct', pred['utilization_pct']):.1f}%"),
                            ("Pay-to-Bill Ratio (6M)", f"{eng.get('pay_to_bill_pct', 0.0):.1f}%"),
                            ("Delayed Months (of 6)", f"{eng.get('months_delayed', 0)}"),
                            ("Avg Monthly Statement", f"NT$ {eng.get('avg_bill_amt', 0):,.0f}"),
                            ("Avg Monthly Payment", f"NT$ {eng.get('avg_pay_amt', 0):,.0f}"),
                        ]
                    ),
                    unsafe_allow_html=True,
                )
                st.markdown(
                    "<div style='font-size: 0.82rem; font-weight: 600; color: #202B27; margin: 0.9rem 0 0.35rem;'>Summary</div>",
                    unsafe_allow_html=True,
                )
                for line in pred["insights"]:
                    st.markdown(
                        f"<div style='font-size: 0.81rem; color: #77817B; margin-bottom: 0.25rem; line-height: 1.45;'>• {line}</div>",
                        unsafe_allow_html=True,
                    )

        with r_right:
            if pred.get("explanation"):
                with st.container(border=True):
                    st.plotly_chart(
                        build_contribution_waterfall_chart(pred["explanation"], height=330),
                        width="stretch",
                    )
                    st.caption(
                        "Credit Score Proxy uses `round(850 - 550 × P(default))`. "
                        "Attributions show how the trained model produced this specific prediction."
                    )
