-- HR Analytics Dashboard — Schema & Business Analysis Queries

DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    employee_id       INT PRIMARY KEY,
    employee_name      VARCHAR(100),
    department          VARCHAR(50),
    job_level           VARCHAR(20),
    age                  INT,
    gender               VARCHAR(10),
    tenure_years         DECIMAL(4,1),
    monthly_salary       INT,
    job_satisfaction     INT,
    work_life_balance    INT,
    overtime             VARCHAR(5),
    hire_date            DATE,
    attrition            VARCHAR(5)
);

-- Import: employees.csv

-- ============================================================
-- BUSINESS ANALYSIS QUERIES
-- ============================================================

-- 1. Overall Attrition Rate
SELECT ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM employees;

-- 2. Department-wise Turnover
SELECT department,
    COUNT(*) AS headcount,
    ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM employees
GROUP BY department
ORDER BY attrition_rate_pct DESC;

-- 3. Salary Analysis by Department & Job Level
SELECT department, job_level,
    COUNT(*) AS headcount,
    ROUND(AVG(monthly_salary),0) AS avg_salary,
    MIN(monthly_salary) AS min_salary,
    MAX(monthly_salary) AS max_salary
FROM employees
GROUP BY department, job_level
ORDER BY department, avg_salary DESC;

-- 4. Age Distribution
SELECT
    CASE
        WHEN age < 25 THEN '<25'
        WHEN age < 35 THEN '25-34'
        WHEN age < 45 THEN '35-44'
        WHEN age < 55 THEN '45-54'
        ELSE '55+'
    END AS age_group,
    COUNT(*) AS headcount
FROM employees GROUP BY 1 ORDER BY 1;

-- 5. Employee Satisfaction vs Attrition
SELECT job_satisfaction,
    COUNT(*) AS headcount,
    ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM employees
GROUP BY job_satisfaction ORDER BY job_satisfaction;

-- 6. Overtime Impact on Attrition
SELECT overtime,
    COUNT(*) AS headcount,
    ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM employees
GROUP BY overtime;

-- 7. Tenure vs Attrition
SELECT
    CASE
        WHEN tenure_years < 1 THEN '<1 year'
        WHEN tenure_years < 3 THEN '1-3 years'
        WHEN tenure_years < 5 THEN '3-5 years'
        ELSE '5+ years'
    END AS tenure_bucket,
    COUNT(*) AS headcount,
    ROUND(100.0*SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS attrition_rate_pct
FROM employees GROUP BY 1 ORDER BY 1;

-- 8. Gender Distribution by Department
SELECT department, gender, COUNT(*) AS headcount
FROM employees GROUP BY department, gender ORDER BY department;
