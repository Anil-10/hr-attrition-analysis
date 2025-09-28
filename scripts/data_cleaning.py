"""
data_cleaning.py
----------------
Cleans the raw HR employee dataset:
  - Fills missing income/satisfaction values
  - Encodes ordinal satisfaction/education scales
  - Adds derived columns: SalaryBand, TenureBand, AttritionFlag
"""

import pandas as pd
import numpy as np
from pathlib import Path

RAW   = Path(__file__).resolve().parents[1] / "data" / "raw"       / "hr_employees.csv"
CLEAN = Path(__file__).resolve().parents[1] / "data" / "processed" / "hr_cleaned.csv"

SATISFACTION_MAP = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}
EDUCATION_MAP    = {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"}
PERF_MAP         = {1: "Low", 2: "Good", 3: "Excellent", 4: "Outstanding"}


def clean(df: pd.DataFrame) -> pd.DataFrame:
    print(f"Raw shape: {df.shape}")
    print("Missing:\n", df.isnull().sum()[df.isnull().sum() > 0])

    # Fill missing MonthlyIncome with dept median
    df["MonthlyIncome"] = df.groupby("Department")["MonthlyIncome"].transform(
        lambda x: x.fillna(x.median())
    )

    # Fill missing JobSatisfaction with mode
    df["JobSatisfaction"] = df["JobSatisfaction"].fillna(df["JobSatisfaction"].mode()[0])

    df = df.drop_duplicates(subset="EmployeeID")

    # Label encode ordinals for readability
    df["JobSatisfactionLabel"]  = df["JobSatisfaction"].map(SATISFACTION_MAP)
    df["EnvSatisfactionLabel"]  = df["EnvironmentSatisfaction"].map(SATISFACTION_MAP)
    df["WorkLifeLabel"]         = df["WorkLifeBalance"].map(SATISFACTION_MAP)
    df["EducationLabel"]        = df["Education"].map(EDUCATION_MAP)
    df["PerformanceLabel"]      = df["PerformanceRating"].map(PERF_MAP)

    # Derived features
    df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)

    df["SalaryBand"] = pd.cut(
        df["MonthlyIncome"],
        bins=[0, 4000, 8000, 13000, 25000],
        labels=["Low", "Mid", "High", "Senior"]
    )
    df["TenureBand"] = pd.cut(
        df["YearsAtCompany"],
        bins=[-1, 1, 3, 7, 15, 40],
        labels=["<1yr", "1-3yr", "3-7yr", "7-15yr", "15+yr"]
    )

    print(f"\nCleaned shape: {df.shape}")
    print(f"Attrition rate: {df['AttritionFlag'].mean()*100:.1f}%")
    return df


if __name__ == "__main__":
    df = pd.read_csv(RAW)
    df = clean(df)
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False)
    print(f"Saved -> {CLEAN}")
