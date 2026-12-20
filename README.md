# CredSight AI

A clean, minimal, light-fintech credit scoring and risk prediction application built on the **UCI Default of Credit Card Clients Dataset (ID: 350, 30,000 records)**.

---

## 1. Navigation & Pages

All navigation lives exclusively in the fixed left sidebar (`#172B26`):

- **Overview** — Welcome summary, total dataset records, model accuracy, non-default/default counts, credit risk distribution donut, and system snapshot.
- **Credit Assessment** — Aligned 23-feature underwriting form (`limit_bal`, demographics, 6-month payment history, 6-month outstanding bills & previous payments), prominent **Predict Credit Risk** button, risk category badge, probability/score metrics, supporting indicators, and SHAP/linear feature contribution chart.
- **Model Performance** — Champion summary cards, full metrics table (`Accuracy`, `Precision`, `Recall`, `F1-Score`, `ROC-AUC`, `PR-AUC`), model metric comparison chart, confusion matrix selector, and ROC curve overlay.
- **Dataset Explorer** — Dataset metadata, record/column counts, missing value audit, duplicate row count, filterable CSV preview, and basic descriptive statistics.
- **About** — Project introduction, objectives, technologies used, algorithms implemented, end-to-end workflow, and responsible AI disclaimer.

---

## 2. Design Palette

| Role | Color |
| :--- | :--- |
| Main background | `#F5F6F2` |
| Sidebar | `#172B26` |
| Primary accent | `#3C8065` |
| Secondary accent | `#A7C4AE` |
| Cards | `#FFFFFF` |
| Main text | `#202B27` |
| Secondary text | `#77817B` |
| Borders | `#E5EAE5` |

---

## 3. Dataset & Models

All metrics load directly from `dataset/` and `models/model_metrics.json` (80/20 stratified split: 24,000 train / 6,000 test, 3-fold Stratified CV):

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | PR-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gradient Boosting** *(Champion)* | `0.8203` | `0.6698` | `0.3700` | `0.4767` | `0.7839` | `0.5605` |
| **Random Forest** | `0.7680` | `0.4807` | `0.6104` | `0.5378` | `0.7787` | `0.5558` |
| **Decision Tree** | `0.7572` | `0.4636` | `0.6247` | `0.5323` | `0.7725` | `0.5282` |
| **Logistic Regression** | `0.7427` | `0.4402` | `0.6021` | `0.5086` | `0.7463` | `0.4980` |

---

## 4. How to Run (Windows)

```powershell
cd C:\Users\HRITHIK\.gemini\antigravity\scratch\CodeAlpha_CreditScoringModel
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

### Run Tests
```powershell
python -m unittest discover -s tests -v
```
