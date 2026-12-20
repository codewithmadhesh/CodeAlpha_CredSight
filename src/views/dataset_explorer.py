"""Dataset Explorer Page — Straightforward info, preview, missing values & basic statistics."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.services import get_cached_dataset
from src.styles import render_kpi_card, render_mock_banner, render_stat_rows


def render_dataset_explorer_page() -> None:
    """Render a clean, minimal Dataset Explorer backed by the real UCI ID 350 dataset."""
    try:
        df, meta = get_cached_dataset()
    except Exception as e:
        render_mock_banner("Dataset Unavailable", f"Could not load dataset: {e}")
        return

    total_rows, total_cols = df.shape
    missing_total = int(df.isna().sum().sum())
    dup_rows = int(df.duplicated().sum())

    # Top Summary Cards
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Number of Records", f"{total_rows:,}", "Account observations", "Database", "primary")
    with k2:
        render_kpi_card("Number of Columns", f"{total_cols}", f"{total_cols - 1} features + target", "Layers", "primary")
    with k3:
        render_kpi_card("Missing Values", f"{missing_total:,}", "0.00% null cells" if missing_total == 0 else "Check audit table", "CheckCircle", "primary")
    with k4:
        render_kpi_card("Duplicate Rows", f"{dup_rows:,}", f"{dup_rows / max(total_rows, 1) * 100:.2f}% of dataset", "AlertCircle", "amber")

    st.markdown("<div style='height: 0.7rem;'></div>", unsafe_allow_html=True)

    # Dataset Information
    with st.container(border=True):
        st.markdown('<div class="cs-section-heading">Dataset Information</div>', unsafe_allow_html=True)
        st.markdown(
            render_stat_rows(
                [
                    ("Dataset Name", meta.get("dataset_name", "UCI Default of Credit Card Clients")),
                    ("Repository ID", f"UCI ML Repository ID: {meta.get('dataset_id', 350)}"),
                    ("Source", meta.get("source", "Local Cache")),
                    ("Target Column", str(meta.get("target_variable", "default"))),
                    ("Default Rate", f"{meta.get('default_rate_pct', 22.12):.2f}%"),
                    ("Last Synced", str(meta.get("last_loaded", "Available locally"))),
                ]
            ),
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

    # Dataset Preview
    with st.container(border=True):
        c_head, c_filter = st.columns([2, 1], vertical_alignment="center")
        with c_head:
            st.markdown('<div class="cs-section-heading">Dataset Preview</div>', unsafe_allow_html=True)
            st.markdown('<div class="cs-section-sub">Showing the first 50 matching rows from the loaded CSV.</div>', unsafe_allow_html=True)
        with c_filter:
            target_filter = st.selectbox(
                "Filter by Target",
                options=["All Rows", "Non-Default (0)", "Default (1)"],
                key="de_target_filter",
            )

        preview_df = df
        if target_filter == "Non-Default (0)":
            preview_df = df[df["default"] == 0]
        elif target_filter == "Default (1)":
            preview_df = df[df["default"] == 1]

        st.dataframe(preview_df.head(50), width="stretch", height=320)
        st.download_button(
            label="Download Dataset (.csv)",
            data=preview_df.to_csv(index=False).encode("utf-8"),
            file_name="uci_credit_card_clients.csv",
            mime="text/csv",
        )

    st.markdown("<div style='height: 0.65rem;'></div>", unsafe_allow_html=True)

    # Missing Values & Basic Feature Statistics
    col_miss, col_stats = st.columns([1, 1.4], gap="medium")
    with col_miss:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">Missing Values by Column</div>', unsafe_allow_html=True)
            miss_df = pd.DataFrame(
                {
                    "Column": df.columns,
                    "Type": [str(df[c].dtype) for c in df.columns],
                    "Missing": [int(df[c].isna().sum()) for c in df.columns],
                    "Missing %": [f"{df[c].isna().mean() * 100:.2f}%" for c in df.columns],
                }
            )
            st.dataframe(miss_df, width="stretch", hide_index=True, height=340)

    with col_stats:
        with st.container(border=True):
            st.markdown('<div class="cs-section-heading">Basic Feature Statistics</div>', unsafe_allow_html=True)
            stats_df = df.describe().T[["mean", "std", "min", "50%", "max"]].round(2)
            stats_df = stats_df.rename(columns={"50%": "median"})
            st.dataframe(stats_df, width="stretch", height=340)
