# Functional Requirement Document (FRD)
**Project:** Employee Attrition & Workforce Analytics Dashboard | **Linked BRD:** BRD.md

## 1. Data Source
`employees.csv` — 1 row per employee, including department, job level, salary, satisfaction scores, and attrition flag.

## 2. Data Cleaning (Power Query)
1. Standardize department/job-level labels
2. Enforce numeric types (salary, tenure, satisfaction scores)
3. Create calculated age-group and tenure-bucket columns

## 3. Dashboard Pages
- **Workforce Overview** — KPI cards (Headcount, Attrition Rate, Avg Salary, Avg Satisfaction)
- **Attrition Analysis** — attrition by department, tenure, overtime
- **Compensation** — salary by department/job level
- **Demographics** — age distribution, gender split by department

## 4. DAX Measures Required
See `dax/dax_measures.txt`: Attrition Rate %, Avg Salary, Avg Tenure, Avg Job Satisfaction, Overtime % of Workforce.

## 5. Filters / Slicers
Department, Job Level, Overtime, Gender.

## 6. Non-Functional Requirements
Load time < 5s; monthly scheduled refresh.
