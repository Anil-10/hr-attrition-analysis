# 👥 HR Employee Attrition Analysis

> **A complete, industry-style HR analytics portfolio project**  
> Understanding why employees leave — and building data-driven retention strategies.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.1-150458?logo=pandas)](https://pandas.pydata.org)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.12-4C72B0)](https://seaborn.pydata.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)](https://streamlit.io)
[![SQL](https://img.shields.io/badge/SQL-10%20Queries-orange?logo=postgresql)](sql/attrition_queries.sql)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 🎯 Business Problem

A mid-sized organization with 2,000+ employees is facing an annual attrition rate of **~22%**, costing the company an estimated **$4–6 million per year** in recruitment, training, and productivity loss (assuming replacement cost = 50–200% of annual salary).

**This project answers:**
- Which departments and roles have the highest attrition?
- What are the key drivers of employee exits (overtime, salary, satisfaction)?
- Who are the highest-risk employees still at the company?
- What interventions will have the greatest retention ROI?

---

## 📁 Project Structure

```
hr-attrition-analysis/
│
├── data/
│   ├── raw/                      # Synthetic HR dataset (2000 employees)
│   └── processed/                # Cleaned dataset with derived features
│
├── notebooks/
│   └── attrition_analysis.ipynb  # End-to-end Jupyter notebook
│
├── scripts/
│   ├── generate_data.py          # Synthetic data generator
│   ├── data_cleaning.py          # Preprocessing pipeline
│   └── eda_analysis.py           # EDA + 7 visualizations
│
├── sql/
│   └── attrition_queries.sql     # 10 business SQL queries
│
├── dashboard/
│   └── streamlit_app.py          # Interactive Streamlit dashboard
│
├── visualizations/               # Saved PNG charts
├── insights.md                   # Key findings and recommendations
├── requirements.txt
└── README.md
```

---

## 🔍 Key Insights

| # | Insight | Impact |
|---|---------|--------|
| 1 | Overtime employees have 38% attrition vs 14% non-overtime | 2.7× risk multiplier |
| 2 | < 3 year tenure = 51% of all exits | Fix onboarding urgently |
| 3 | Low salary band ($<4K) has 34% attrition rate | Compensation review needed |
| 4 | Frequent travelers: 29% attrition vs 13% non-travelers | Travel policy revision |
| 5 | Zero training = 27% attrition vs 16% with 3+ sessions | Mandate L&D programs |
| 6 | Sales dept has highest attrition (26%) | Restructure incentives |

> Full analysis in [insights.md](insights.md)

---

## 📊 Visualizations

| Chart | Description |
|-------|-------------|
| `01_attrition_overview.png` | Overall rate + attrition by department |
| `02_age_attrition.png` | Age distribution and age group attrition |
| `03_salary_attrition.png` | Income box plot + salary band attrition |
| `04_overtime_travel.png` | Overtime and travel impact on exits |
| `05_satisfaction_heatmap.png` | Dept × satisfaction attrition heatmap |
| `06_tenure_attrition.png` | Attrition by years at company |
| `07_correlation_heatmap.png` | Feature correlation matrix |

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| Pandas / NumPy | Data manipulation |
| Matplotlib / Seaborn | Static visualizations |
| Plotly | Interactive dashboard charts |
| Streamlit | Web dashboard |
| SQL (MySQL) | HR metrics queries |
| Jupyter Notebook | End-to-end analysis |

---

## 🚀 Quick Start

```bash
git clone https://github.com/Anil-10/hr-attrition-analysis.git
cd hr-attrition-analysis
pip install -r requirements.txt
python scripts/generate_data.py
python scripts/data_cleaning.py
python scripts/eda_analysis.py
streamlit run dashboard/streamlit_app.py
```

---

## 👤 Author

**Anil** | Aspiring Data Analyst  
📧 anilsabavat512@gmail.com | 🔗 [GitHub](https://github.com/Anil-10)

*Dataset is synthetic and generated for educational/portfolio purposes.*
