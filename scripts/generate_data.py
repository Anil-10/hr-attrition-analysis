"""
generate_data.py
----------------
Generates a realistic synthetic HR employee attrition dataset.
Mirrors IBM HR Analytics benchmark structure.
Saves to data/raw/hr_employees.csv
"""

import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(7)
N = 2000

DEPARTMENTS = ["Sales", "R&D", "HR", "Finance", "IT", "Marketing", "Operations"]
DEPT_WEIGHTS = [0.22, 0.25, 0.08, 0.12, 0.15, 0.10, 0.08]

JOB_ROLES = {
    "Sales":       ["Sales Executive", "Sales Representative", "Sales Manager"],
    "R&D":         ["Research Scientist", "Laboratory Technician", "Manager"],
    "HR":          ["HR Executive", "HR Manager"],
    "Finance":     ["Finance Analyst", "Senior Finance Analyst"],
    "IT":          ["Software Engineer", "Senior Engineer", "IT Manager"],
    "Marketing":   ["Marketing Analyst", "Marketing Manager"],
    "Operations":  ["Operations Analyst", "Operations Manager"],
}

EDU_FIELDS = ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Human Resources", "Other"]
EDU_LEVELS = [1, 2, 3, 4, 5]  # Below College to Doctor


def generate_employees(n: int) -> pd.DataFrame:
    emp_ids = [f"EMP-{str(i+1).zfill(5)}" for i in range(n)]
    age     = np.clip(np.random.normal(36, 9, n).astype(int), 18, 60)
    gender  = np.random.choice(["Male", "Female"], n, p=[0.60, 0.40])

    dept    = np.random.choice(DEPARTMENTS, n, p=DEPT_WEIGHTS)
    roles   = [np.random.choice(JOB_ROLES[d]) for d in dept]
    edu_field = np.random.choice(EDU_FIELDS, n, p=[0.30, 0.20, 0.12, 0.18, 0.10, 0.10])
    education = np.random.choice(EDU_LEVELS, n, p=[0.10, 0.20, 0.35, 0.28, 0.07])

    years_at_company = np.clip(np.random.exponential(6, n).astype(int), 0, 35)
    years_in_role    = np.clip(years_at_company * np.random.uniform(0.3, 1.0, n), 0, years_at_company).astype(int)
    years_since_promo = np.clip(np.random.exponential(3, n).astype(int), 0, years_at_company)

    # Salary correlated with age, education, years at company
    base_salary = 30000 + (age - 18) * 1200 + education * 5000 + years_at_company * 800
    monthly_income = np.clip(base_salary + np.random.normal(0, 5000, n), 2000, 20000).astype(int)

    performance_rating = np.random.choice([1, 2, 3, 4], n, p=[0.03, 0.10, 0.60, 0.27])
    job_satisfaction  = np.random.choice([1, 2, 3, 4], n, p=[0.12, 0.18, 0.43, 0.27])
    env_satisfaction  = np.random.choice([1, 2, 3, 4], n, p=[0.10, 0.20, 0.40, 0.30])
    work_life_balance = np.random.choice([1, 2, 3, 4], n, p=[0.05, 0.20, 0.50, 0.25])

    overtime = np.random.choice(["Yes", "No"], n, p=[0.28, 0.72])
    business_travel = np.random.choice(
        ["Non-Travel", "Travel_Rarely", "Travel_Frequently"], n, p=[0.20, 0.60, 0.20]
    )
    num_companies = np.clip(np.random.poisson(2.5, n), 0, 9).astype(int)
    distance_home = np.clip(np.random.exponential(9, n).astype(int), 1, 29)
    training_last_year = np.random.choice([0, 1, 2, 3, 4, 5, 6], n,
                                          p=[0.05, 0.10, 0.25, 0.30, 0.18, 0.08, 0.04])

    # Attrition model: influenced by overtime, satisfaction, tenure, salary
    attrition_score = (
        0.20 * (overtime == "Yes") +
        0.15 * (job_satisfaction == 1) +
        0.12 * (years_at_company < 2) +
        0.10 * (work_life_balance == 1) +
        0.08 * (business_travel == "Travel_Frequently") +
        0.10 * (monthly_income < 4000) +
        0.08 * (distance_home > 20) +
        np.random.uniform(0, 0.17, n)
    )
    attrition = (attrition_score > 0.35).astype(str)
    attrition = np.where(attrition == "True", "Yes", "No")

    df = pd.DataFrame({
        "EmployeeID":         emp_ids,
        "Age":                age,
        "Gender":             gender,
        "Department":         dept,
        "JobRole":            roles,
        "EducationField":     edu_field,
        "Education":          education,
        "MonthlyIncome":      monthly_income,
        "YearsAtCompany":     years_at_company,
        "YearsInCurrentRole": years_in_role,
        "YearsSinceLastPromotion": years_since_promo,
        "NumCompaniesWorked": num_companies,
        "OverTime":           overtime,
        "BusinessTravel":     business_travel,
        "DistanceFromHome":   distance_home,
        "PerformanceRating":  performance_rating,
        "JobSatisfaction":    job_satisfaction,
        "EnvironmentSatisfaction": env_satisfaction,
        "WorkLifeBalance":    work_life_balance,
        "TrainingLastYear":   training_last_year,
        "Attrition":          attrition,
    })

    # Inject ~2% missing values in MonthlyIncome and JobSatisfaction
    for col in ["MonthlyIncome", "JobSatisfaction"]:
        mask = np.random.random(n) < 0.02
        df.loc[mask, col] = np.nan

    return df


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "data" / "raw" / "hr_employees.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df = generate_employees(N)
    df.to_csv(out, index=False)
    attrition_rate = (df["Attrition"] == "Yes").mean() * 100
    print(f"Saved: {out}  |  Rows: {len(df)}  |  Attrition rate: {attrition_rate:.1f}%")
    print(df.head(3).to_string())
