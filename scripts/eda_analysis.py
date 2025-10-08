"""
eda_analysis.py
---------------
EDA for HR Employee Attrition dataset.
Generates and saves visualizations to visualizations/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "processed" / "hr_cleaned.csv"
VIZ  = Path(__file__).resolve().parents[1] / "visualizations"
VIZ.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
ATTRITION_PALETTE = {"Yes": "#e74c3c", "No": "#2ecc71"}


def load():
    df = pd.read_csv(DATA)
    print(f"Dataset: {df.shape[0]} rows x {df.shape[1]} cols")
    return df


# 1. Overall attrition rate
def plot_attrition_overview(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    counts = df["Attrition"].value_counts()
    axes[0].pie(counts.values, labels=counts.index, autopct="%1.1f%%",
                colors=["#2ecc71","#e74c3c"], startangle=90, pctdistance=0.8)
    axes[0].set_title("Overall Attrition Rate", fontweight="bold")

    dept_attr = df.groupby("Department")["AttritionFlag"].mean().sort_values(ascending=False) * 100
    axes[1].barh(dept_attr.index, dept_attr.values, color=["#e74c3c" if v > 15 else "#3498db" for v in dept_attr.values])
    axes[1].set_xlabel("Attrition Rate (%)")
    axes[1].set_title("Attrition Rate by Department", fontweight="bold")
    for i, v in enumerate(dept_attr.values):
        axes[1].text(v + 0.3, i, f"{v:.1f}%", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "01_attrition_overview.png", dpi=150)
    plt.close()
    print("Saved: 01_attrition_overview.png")


# 2. Age and attrition
def plot_age_attrition(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sns.histplot(data=df, x="Age", hue="Attrition", bins=20,
                 palette=ATTRITION_PALETTE, ax=axes[0], alpha=0.7)
    axes[0].set_title("Age Distribution by Attrition", fontweight="bold")

    age_bins = pd.cut(df["Age"], bins=[17,25,35,45,60], labels=["18-25","26-35","36-45","46-60"])
    age_attr = df.groupby(age_bins, observed=True)["AttritionFlag"].mean() * 100
    axes[1].bar(age_attr.index, age_attr.values, color=["#e74c3c" if v > 15 else "#3498db" for v in age_attr.values])
    axes[1].set_title("Attrition Rate by Age Group", fontweight="bold")
    axes[1].set_ylabel("Attrition Rate (%)")
    for i, v in enumerate(age_attr.values):
        axes[1].text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "02_age_attrition.png", dpi=150)
    plt.close()
    print("Saved: 02_age_attrition.png")


# 3. Salary and attrition
def plot_salary_attrition(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sns.boxplot(data=df, x="Attrition", y="MonthlyIncome",
                palette=ATTRITION_PALETTE, ax=axes[0])
    axes[0].set_title("Monthly Income vs Attrition", fontweight="bold")
    axes[0].set_ylabel("Monthly Income ($)")
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    salary_attr = df.groupby("SalaryBand", observed=True)["AttritionFlag"].mean() * 100
    axes[1].bar(salary_attr.index, salary_attr.values,
                color=["#e74c3c","#f39c12","#3498db","#2ecc71"])
    axes[1].set_title("Attrition Rate by Salary Band", fontweight="bold")
    axes[1].set_ylabel("Attrition Rate (%)")
    for i, v in enumerate(salary_attr.values):
        axes[1].text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "03_salary_attrition.png", dpi=150)
    plt.close()
    print("Saved: 03_salary_attrition.png")


# 4. Overtime and travel impact
def plot_overtime_travel(df):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    ot_attr = df.groupby("OverTime")["AttritionFlag"].mean() * 100
    colors_ot = ["#2ecc71","#e74c3c"]
    axes[0].bar(ot_attr.index, ot_attr.values, color=colors_ot)
    axes[0].set_title("Attrition Rate: Overtime vs No Overtime", fontweight="bold")
    axes[0].set_ylabel("Attrition Rate (%)")
    for i, v in enumerate(ot_attr.values):
        axes[0].text(i, v + 0.5, f"{v:.1f}%", ha="center", fontsize=11, fontweight="bold")

    travel_attr = df.groupby("BusinessTravel")["AttritionFlag"].mean().sort_values(ascending=False) * 100
    axes[1].bar(travel_attr.index, travel_attr.values,
                color=["#e74c3c","#f39c12","#2ecc71"])
    axes[1].set_title("Attrition by Business Travel Frequency", fontweight="bold")
    axes[1].set_ylabel("Attrition Rate (%)")
    for i, v in enumerate(travel_attr.values):
        axes[1].text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(VIZ / "04_overtime_travel.png", dpi=150)
    plt.close()
    print("Saved: 04_overtime_travel.png")


# 5. Satisfaction heatmap
def plot_satisfaction_heatmap(df):
    sat_dept = df.pivot_table(
        values="AttritionFlag", index="Department",
        columns="JobSatisfactionLabel", aggfunc="mean"
    ) * 100
    col_order = ["Low","Medium","High","Very High"]
    sat_dept = sat_dept.reindex(columns=[c for c in col_order if c in sat_dept.columns])

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.heatmap(sat_dept, annot=True, fmt=".1f", cmap="RdYlGn_r",
                ax=ax, cbar_kws={"label": "Attrition Rate (%)"})
    ax.set_title("Attrition Rate (%) by Department and Job Satisfaction", fontweight="bold")
    plt.tight_layout()
    fig.savefig(VIZ / "05_satisfaction_heatmap.png", dpi=150)
    plt.close()
    print("Saved: 05_satisfaction_heatmap.png")


# 6. Tenure vs attrition
def plot_tenure(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    tenure_attr = df.groupby("TenureBand", observed=True)["AttritionFlag"].mean().sort_index() * 100
    bars = ax.bar(tenure_attr.index, tenure_attr.values,
                  color=["#e74c3c","#e67e22","#f1c40f","#2ecc71","#2ecc71"])
    for bar, v in zip(bars, tenure_attr.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f"{v:.1f}%", ha="center", fontsize=9, fontweight="bold")
    ax.set_title("Attrition Rate by Tenure Band", fontweight="bold")
    ax.set_ylabel("Attrition Rate (%)")
    ax.set_xlabel("Years at Company")
    plt.tight_layout()
    fig.savefig(VIZ / "06_tenure_attrition.png", dpi=150)
    plt.close()
    print("Saved: 06_tenure_attrition.png")


# 7. Correlation heatmap of numerical features
def plot_correlation(df):
    num_cols = ["Age","MonthlyIncome","YearsAtCompany","YearsInCurrentRole",
                "YearsSinceLastPromotion","NumCompaniesWorked","DistanceFromHome",
                "JobSatisfaction","WorkLifeBalance","TrainingLastYear","AttritionFlag"]
    corr = df[num_cols].corr()

    fig, ax = plt.subplots(figsize=(11, 8))
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm",
                center=0, linewidths=0.5, ax=ax)
    ax.set_title("Feature Correlation Heatmap", fontweight="bold")
    plt.tight_layout()
    fig.savefig(VIZ / "07_correlation_heatmap.png", dpi=150)
    plt.close()
    print("Saved: 07_correlation_heatmap.png")


if __name__ == "__main__":
    df = load()
    print(f"Attrition rate: {df['AttritionFlag'].mean()*100:.1f}%")
    print(f"Avg monthly income: ${df['MonthlyIncome'].mean():,.0f}")
    plot_attrition_overview(df)
    plot_age_attrition(df)
    plot_salary_attrition(df)
    plot_overtime_travel(df)
    plot_satisfaction_heatmap(df)
    plot_tenure(df)
    plot_correlation(df)
    print("\nAll visualizations saved.")
