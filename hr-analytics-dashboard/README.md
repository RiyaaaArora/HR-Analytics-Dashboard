# 👥 Employee Attrition & Workforce Analytics Dashboard

**Power BI &nbsp;|&nbsp; Excel &nbsp;|&nbsp; SQL &nbsp;|&nbsp; DAX**

## 📌 Situation
HR managers struggled to understand employee turnover and recruitment effectiveness.

## 🎯 Task
Develop dashboards to monitor employee performance and attrition trends.

## 🔧 Action
- Collected HR requirements → BRD & FRD (`/docs`)
- Built dashboards covering Attrition Rate, Department-wise Turnover, Salary Analysis, Age Distribution, Employee Satisfaction
- Developed DAX measures for retention KPIs (`/dax`)
- Wrote SQL for department, salary, and satisfaction breakdowns (`/sql`)
- Validated all KPIs in Python (`/python`)

## 📊 Result

| Metric | Value |
|---|---|
| Overall Attrition Rate | 30.3% |
| Average Monthly Salary | $67,448 |
| Average Job Satisfaction | 2.93 / 5 |
| Highest-Attrition Department | Marketing (35.5%) |

- Identified departments with highest attrition (Marketing, followed by Sales) for targeted retention action
- Confirmed low job satisfaction and overtime as leading attrition drivers
- Helped HR prioritize retention initiatives by department and tenure band

![Attrition by Department](charts/attrition_by_department.png)
![Salary by Department](charts/salary_by_department.png)
![Age Distribution](charts/age_distribution.png)
![Attrition by Satisfaction](charts/attrition_by_satisfaction.png)

## 🗂️ Repository Structure
```
hr-analytics-dashboard/
├── data/               # employees.csv
├── sql/                # schema + business analysis queries
├── dax/                # Power BI DAX measures
├── python/             # data generator + KPI/chart analysis
├── charts/             # output PNG charts
├── docs/                # BRD.md, FRD.md
└── README.md
```

## ▶️ How to Reproduce
```bash
cd python
pip install faker pandas numpy matplotlib
python generate_data.py
python analysis.py
```
For Power BI: import `employees.csv`, paste measures from `dax/dax_measures.txt`, and build slicers on `department`, `job_level`, and `overtime`.

## 💡 Recommendations
1. Launch a targeted retention program in Marketing and Sales, the highest-attrition departments.
2. Review overtime policy — overtime employees show meaningfully higher attrition.
3. Introduce satisfaction pulse surveys for employees under 1 year of tenure, the highest-risk group.
