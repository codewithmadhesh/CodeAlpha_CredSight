"""Plotly visualization helpers for CredSight AI — Minimal Light Fintech Theme.

Palette:
- Main background:  #F5F6F2
- Cards:            #FFFFFF
- Primary accent:   #3C8065
- Secondary accent: #A7C4AE
- Main text:        #202B27
- Secondary text:   #77817B
- Borders/Grid:     #E5EAE5
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

RISK_COLORS: dict[str, str] = {
    "Low Risk": "#3C8065",
    "Moderate Risk": "#C8963E",
    "Medium Risk": "#C8963E",
    "High Risk": "#B84A4A",
    "Non-Default": "#3C8065",
    "Non-Default (0)": "#3C8065",
    "Default": "#B84A4A",
    "Default (1)": "#B84A4A",
}

MODEL_COLORS: dict[str, str] = {
    "Gradient Boosting": "#3C8065",
    "Random Forest": "#6D9E83",
    "Decision Tree": "#A7C4AE",
    "Logistic Regression": "#77817B",
}

FONT_FAMILY = "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
MONO_FAMILY = "JetBrains Mono, ui-monospace, monospace"
GRID_COLOR = "#E5EAE5"
CARD_BG = "#FFFFFF"


def _apply_clean_layout(fig: go.Figure, title: str, height: int = 330) -> go.Figure:
    """Apply consistent minimal light fintech Plotly layout."""
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(size=13.5, color="#202B27", family=FONT_FAMILY),
            x=0.01,
            y=0.96,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#77817B", size=11, family=FONT_FAMILY),
        margin=dict(l=12, r=12, t=44, b=20),
        height=height,
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_size=12,
            font_family=FONT_FAMILY,
            font_color="#202B27",
            bordercolor="#E5EAE5",
        ),
    )
    return fig


def build_risk_distribution_donut(
    non_defaults: int, defaults: int, height: int = 300
) -> go.Figure:
    """Clean donut chart of actual credit risk distribution."""
    df_pie = pd.DataFrame(
        {
            "Category": ["Non-Default (0)", "Default (1)"],
            "Accounts": [non_defaults, defaults],
        }
    )
    fig = px.pie(
        df_pie,
        names="Category",
        values="Accounts",
        hole=0.64,
        color="Category",
        color_discrete_map={"Non-Default (0)": "#3C8065", "Default (1)": "#B84A4A"},
    )
    fig.update_traces(
        textposition="outside",
        textinfo="percent+label",
        textfont=dict(size=11.5, color="#202B27"),
        marker=dict(line=dict(color="#FFFFFF", width=2)),
        hovertemplate="<b>%{label}</b><br>%{value:,} accounts (%{percent})<extra></extra>",
    )
    fig.update_layout(showlegend=False)
    return _apply_clean_layout(fig, "Credit Risk Distribution", height=height)


def build_risk_distribution_chart(df: pd.DataFrame, is_live: bool = True) -> go.Figure:
    """Donut chart for risk category proportions."""
    counts = df["Risk Category"].value_counts().reset_index()
    counts.columns = ["Risk Category", "Accounts"]
    fig = px.pie(
        counts,
        names="Risk Category",
        values="Accounts",
        hole=0.64,
        color="Risk Category",
        color_discrete_map=RISK_COLORS,
    )
    fig.update_traces(
        textposition="outside",
        textinfo="percent+label",
        textfont=dict(size=11, color="#202B27"),
        marker=dict(line=dict(color="#FFFFFF", width=2)),
    )
    fig.update_layout(showlegend=False)
    return _apply_clean_layout(fig, "Portfolio Risk Distribution", height=300)


def build_model_comparison_chart(
    metrics_df: pd.DataFrame, is_live: bool = True, height: int = 340
) -> go.Figure:
    """Simple grouped bar chart comparing available models across evaluation metrics."""
    metric_cols = [
        c for c in ["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]
        if c in metrics_df.columns
    ]
    melted = metrics_df.melt(
        id_vars="Model", value_vars=metric_cols, var_name="Metric", value_name="Score"
    )
    fig = px.bar(
        melted,
        x="Metric",
        y="Score",
        color="Model",
        barmode="group",
        color_discrete_map=MODEL_COLORS,
        text_auto=".3f",
    )
    fig.update_traces(
        marker=dict(line=dict(color="#FFFFFF", width=0.8)),
        textfont=dict(size=9.5, family=MONO_FAMILY, color="#202B27"),
        textposition="outside",
    )
    fig.update_yaxes(range=[0, 1.05], title="Score", gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_xaxes(title="", gridcolor="rgba(0,0,0,0)")
    fig.update_layout(
        legend=dict(
            orientation="h",
            y=1.14,
            x=0,
            font=dict(color="#202B27", size=11),
            title=dict(text=""),
        )
    )
    return _apply_clean_layout(fig, "Model Metric Comparison", height=height)


def build_roc_curve_chart(
    roc_data: dict[str, tuple[list[float], list[float], float]],
    is_live: bool = True,
    height: int = 325,
) -> go.Figure:
    """Clean ROC curve overlay on light background."""
    fig = go.Figure()
    for model_name, (fpr, tpr, auc_val) in roc_data.items():
        width = 2.4 if model_name == "Gradient Boosting" else 1.8
        fig.add_trace(
            go.Scatter(
                x=fpr,
                y=tpr,
                mode="lines",
                name=f"{model_name} ({auc_val:.3f})",
                line=dict(width=width, color=MODEL_COLORS.get(model_name, "#3C8065")),
            )
        )
    fig.add_trace(
        go.Scatter(
            x=[0, 1],
            y=[0, 1],
            mode="lines",
            name="Random (0.500)",
            line=dict(dash="dash", color="#B9C2BA", width=1.2),
        )
    )
    fig.update_xaxes(title="False Positive Rate", range=[0, 1], gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_yaxes(title="True Positive Rate", range=[0, 1.02], gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_layout(
        legend=dict(
            orientation="h",
            y=-0.28,
            x=0,
            font=dict(color="#202B27", size=10.5),
            title=dict(text=""),
        )
    )
    return _apply_clean_layout(fig, "ROC Curves (Held-Out Test Set)", height=height)


def build_confusion_matrix_chart(
    matrix: list[list[int]], model_name: str, is_live: bool = True
) -> go.Figure:
    """Clean light-theme 2x2 confusion matrix heatmap."""
    labels = ["Non-Default (0)", "Default (1)"]
    total = max(sum(sum(row) for row in matrix), 1)
    text_labels = [
        [
            f"<b>TN</b><br>{matrix[0][0]:,}<br>({matrix[0][0]/total*100:.1f}%)",
            f"<b>FP</b><br>{matrix[0][1]:,}<br>({matrix[0][1]/total*100:.1f}%)",
        ],
        [
            f"<b>FN</b><br>{matrix[1][0]:,}<br>({matrix[1][0]/total*100:.1f}%)",
            f"<b>TP</b><br>{matrix[1][1]:,}<br>({matrix[1][1]/total*100:.1f}%)",
        ],
    ]
    fig = go.Figure(
        data=go.Heatmap(
            z=matrix,
            x=labels,
            y=labels,
            text=text_labels,
            texttemplate="%{text}",
            textfont={"size": 12.5, "color": "#202B27", "family": MONO_FAMILY},
            colorscale=[[0, "#F5F6F2"], [0.5, "#C7DBC9"], [1, "#72A88A"]],
            showscale=False,
            xgap=4,
            ygap=4,
        )
    )
    fig.update_xaxes(title="Predicted Class", side="bottom")
    fig.update_yaxes(title="Actual Class", autorange="reversed")
    return _apply_clean_layout(fig, f"Confusion Matrix · {model_name}", height=325)


def build_risk_gauge_chart(
    score: int, risk_category: str, is_live: bool = True
) -> go.Figure:
    """Light-theme credit score proxy gauge (300–850)."""
    bar_color = RISK_COLORS.get(risk_category, "#3C8065")
    label = "Credit Score Proxy (300–850)" if is_live else "Credit Score (300–850)"
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"font": {"size": 42, "color": "#202B27", "family": MONO_FAMILY}},
            title={"text": label, "font": {"size": 12, "color": "#77817B", "family": FONT_FAMILY}},
            gauge={
                "axis": {
                    "range": [300, 850],
                    "tickwidth": 1,
                    "tickcolor": "#77817B",
                    "tickfont": {"size": 10, "color": "#77817B", "family": MONO_FAMILY},
                },
                "bar": {"color": bar_color, "thickness": 0.24},
                "bgcolor": "#F5F6F2",
                "borderwidth": 1,
                "bordercolor": "#E5EAE5",
                "steps": [
                    {"range": [300, 575], "color": "#FBECEC"},
                    {"range": [575, 685], "color": "#FBF4E4"},
                    {"range": [685, 850], "color": "#EAF3EE"},
                ],
            },
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=40, b=10),
        height=240,
    )
    return fig


def build_feature_importance_chart(
    importance_rows: list[dict[str, Any]], model_name: str, height: int = 355
) -> go.Figure:
    """Horizontal bar chart of saved permutation feature importances."""
    if not importance_rows:
        return _apply_clean_layout(go.Figure(), f"Feature Importance · {model_name}", height=height)
    imp_df = pd.DataFrame(importance_rows).head(12).sort_values("importance_mean", ascending=True)
    fig = go.Figure(
        go.Bar(
            x=imp_df["importance_mean"],
            y=imp_df["feature"],
            error_x=dict(type="data", array=imp_df["importance_std"], visible=True, color="#77817B", thickness=1.2),
            orientation="h",
            marker=dict(color="#3C8065", line=dict(color="#FFFFFF", width=0.6)),
            cliponaxis=False,
        )
    )
    fig.update_xaxes(title="Mean ROC-AUC Drop on Permutation", gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_yaxes(title="", gridcolor="rgba(0,0,0,0)")
    return _apply_clean_layout(fig, f"Top Permutation Importances · {model_name}", height=height)


def build_global_shap_bar_chart(
    imp_df: pd.DataFrame, unit_label: str, model_name: str, top_n: int = 15, height: int = 410
) -> go.Figure:
    """Horizontal bar chart of global SHAP / standardized coefficient magnitudes."""
    top_df = imp_df.head(top_n).sort_values("importance", ascending=True)
    fig = go.Figure(
        go.Bar(
            x=top_df["importance"],
            y=top_df["label"],
            orientation="h",
            marker=dict(color="#3C8065", line=dict(color="#FFFFFF", width=0.6)),
            text=[f"{v:.4f}" for v in top_df["importance"]],
            textposition="outside",
            textfont=dict(size=10, color="#202B27", family=MONO_FAMILY),
            cliponaxis=False,
        )
    )
    fig.update_xaxes(title=unit_label, gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR)
    fig.update_yaxes(title="", gridcolor="rgba(0,0,0,0)")
    fig = _apply_clean_layout(fig, f"Global Model Attribution · {model_name}", height=height)
    fig.update_layout(margin=dict(l=12, r=54, t=44, b=24))
    return fig
