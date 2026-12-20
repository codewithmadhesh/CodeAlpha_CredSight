"""About Page — Clear, concise overview of CredSight AI."""

from __future__ import annotations

import streamlit as st

from src.styles import render_stat_rows


def render_about_hub() -> None:
    """Render a clean, minimal About page explaining the project, tech stack, and workflow."""
    with st.container(border=True):
        st.markdown('<div class="cs-section-heading">Project Introduction</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div style="font-size: 0.9rem; color: #77817B; line-height: 1.65;">
                <strong style="color: #202B27;">CredSight AI</strong> is an end-to-end machine learning
                credit scoring and risk assessment application. It analyzes historical credit card client data
                from the <strong style="color: #202B27;">UCI Machine Learning Repository (Dataset ID: 350)</strong>
                to estimate the probability of default next month and present clear, interpretable risk classifications.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="medium")
    with c1:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">Project Objectives</div>', unsafe_allow_html=True)
            st.markdown(
                """
                <ul style="font-size: 0.88rem; color: #77817B; line-height: 1.75; margin: 0.35rem 0 0 1.1rem; padding: 0;">
                    <li>Predict credit card default risk using real historical financial data.</li>
                    <li>Build leak-free preprocessing and feature engineering pipelines.</li>
                    <li>Compare multiple classification algorithms using appropriate risk metrics.</li>
                    <li>Provide transparent, human-readable explanations for individual predictions.</li>
                    <li>Deliver a clean, responsive interface for reviewing risk and model quality.</li>
                </ul>
                """,
                unsafe_allow_html=True,
            )

    with c2:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">Technologies Used</div>', unsafe_allow_html=True)
            st.markdown(
                render_stat_rows(
                    [
                        ("Language", "Python"),
                        ("Web Interface", "Streamlit"),
                        ("Machine Learning", "scikit-learn, joblib"),
                        ("Data Analysis", "pandas, NumPy"),
                        ("Visualization", "Plotly"),
                        ("Explainability", "SHAP"),
                        ("Local Audit Log", "SQLite"),
                        ("Dataset Source", "ucimlrepo (UCI ID: 350)"),
                    ]
                ),
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

    c3, c4 = st.columns(2, gap="medium")
    with c3:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">Machine Learning Algorithms Implemented</div>', unsafe_allow_html=True)
            st.markdown(
                render_stat_rows(
                    [
                        ("Gradient Boosting Classifier", "Champion model"),
                        ("Random Forest Classifier", "Balanced ensemble"),
                        ("Decision Tree Classifier", "Interpretable tree"),
                        ("Logistic Regression", "Linear baseline"),
                    ]
                ),
                unsafe_allow_html=True,
            )

    with c4:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">How the System Works</div>', unsafe_allow_html=True)
            st.markdown(
                """
                <ol style="font-size: 0.88rem; color: #77817B; line-height: 1.75; margin: 0.35rem 0 0 1.2rem; padding: 0;">
                    <li><strong style="color: #202B27;">Data Loading:</strong> Loads 30,000 UCI credit card client records with 23 explanatory features.</li>
                    <li><strong style="color: #202B27;">Feature Engineering:</strong> Computes 10 financial indicators (utilization proxy, pay-to-bill ratio, delay stats).</li>
                    <li><strong style="color: #202B27;">Preprocessing:</strong> Applies median imputation, scaling, and one-hot encoding inside scikit-learn pipelines.</li>
                    <li><strong style="color: #202B27;">Training &amp; Evaluation:</strong> Evaluates all four classifiers on a stratified 80/20 split with 3-fold cross-validation.</li>
                    <li><strong style="color: #202B27;">Prediction &amp; Explanation:</strong> Scores applicants in real time and calculates exact SHAP or linear feature attributions.</li>
                </ol>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="cs-note warning">
            <strong>Disclaimer:</strong> CredSight AI is an educational and analytical machine learning project.
            Predictions are empirical estimates based on historical patterns in the UCI dataset and should not
            be used as the sole basis for real financial, lending, or credit decisions.
        </div>
        """,
        unsafe_allow_html=True,
    )
