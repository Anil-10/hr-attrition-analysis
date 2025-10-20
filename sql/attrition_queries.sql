-- ============================================================
-- HR Employee Attrition Analysis — SQL Query Workbook
-- Table: hr_employees
-- ============================================================

-- ── 1. Overall attrition KPIs ────────────────────────────────────────────────
SELECT
    COUNT(*)                                             AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)  AS attrited,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(AVG(MonthlyIncome), 2)                         AS avg_monthly_income,
    ROUND(AVG(Age), 1)                                   AS avg_age,
    ROUND(AVG(YearsAtCompany), 1)                        AS avg_tenure_years
FROM hr_employees;


-- ── 2. Attrition by department ───────────────────────────────────────────────
SELECT
    Department,
    COUNT(*)                                             AS total,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)  AS attrited,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate_pct,
    ROUND(AVG(MonthlyIncome), 0)                         AS avg_salary
FROM hr_employees
GROUP BY Department
ORDER BY attrition_rate_pct DESC;


-- ── 3. Attrition by job role ─────────────────────────────────────────────────
SELECT
    JobRole,
    COUNT(*)                                             AS total,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)  AS attrited,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct,
    ROUND(AVG(MonthlyIncome), 0)                         AS avg_salary
FROM hr_employees
GROUP BY JobRole
ORDER BY attrition_pct DESC;


-- ── 4. Overtime impact on attrition ─────────────────────────────────────────
SELECT
    OverTime,
    COUNT(*)                                             AS employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)  AS attrited,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct,
    ROUND(AVG(MonthlyIncome), 0)                         AS avg_salary
FROM hr_employees
GROUP BY OverTime;


-- ── 5. Attrition by salary band ──────────────────────────────────────────────
SELECT
    CASE
        WHEN MonthlyIncome < 4000  THEN 'Low (<$4K)'
        WHEN MonthlyIncome < 8000  THEN 'Mid ($4K-$8K)'
        WHEN MonthlyIncome < 13000 THEN 'High ($8K-$13K)'
        ELSE 'Senior ($13K+)'
    END AS SalaryBand,
    COUNT(*)                                             AS employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)  AS attrited,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct
FROM hr_employees
GROUP BY SalaryBand
ORDER BY MIN(MonthlyIncome);


-- ── 6. Business travel and attrition ─────────────────────────────────────────
SELECT
    BusinessTravel,
    COUNT(*)                                             AS employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct
FROM hr_employees
GROUP BY BusinessTravel
ORDER BY attrition_pct DESC;


-- ── 7. Job satisfaction vs attrition ────────────────────────────────────────
SELECT
    JobSatisfaction,
    CASE JobSatisfaction WHEN 1 THEN 'Low' WHEN 2 THEN 'Medium'
                         WHEN 3 THEN 'High' WHEN 4 THEN 'Very High' END AS SatisfactionLabel,
    COUNT(*)                                             AS employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct,
    ROUND(AVG(MonthlyIncome), 0)                         AS avg_salary
FROM hr_employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


-- ── 8. Tenure-based attrition ────────────────────────────────────────────────
SELECT
    CASE
        WHEN YearsAtCompany < 1   THEN '<1 Year'
        WHEN YearsAtCompany < 3   THEN '1-3 Years'
        WHEN YearsAtCompany < 7   THEN '3-7 Years'
        WHEN YearsAtCompany < 15  THEN '7-15 Years'
        ELSE '15+ Years'
    END AS TenureBand,
    COUNT(*)                                             AS employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct,
    ROUND(AVG(MonthlyIncome), 0)                         AS avg_salary
FROM hr_employees
GROUP BY TenureBand
ORDER BY MIN(YearsAtCompany);


-- ── 9. High-risk employee profile ────────────────────────────────────────────
-- Employees with 3+ attrition risk factors
SELECT
    EmployeeID, Department, JobRole, Age, MonthlyIncome,
    YearsAtCompany, OverTime, BusinessTravel, JobSatisfaction
FROM hr_employees
WHERE Attrition = 'No'
  AND OverTime = 'Yes'
  AND JobSatisfaction <= 2
  AND MonthlyIncome < 5000
  AND YearsAtCompany < 3
ORDER BY MonthlyIncome;


-- ── 10. Training impact on attrition ────────────────────────────────────────
SELECT
    TrainingLastYear,
    COUNT(*)                                             AS employees,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_pct
FROM hr_employees
GROUP BY TrainingLastYear
ORDER BY TrainingLastYear;
