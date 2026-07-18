"""generate_data.py — Employee Attrition & Workforce Analytics"""
import random
import numpy as np
import pandas as pd
from faker import Faker
from datetime import datetime

fake = Faker()
Faker.seed(21); random.seed(21); np.random.seed(21)
OUT = "../data"

N = 1500
DEPARTMENTS = {
    "Sales": 0.22, "Engineering": 0.28, "HR": 0.08, "Finance": 0.12,
    "Marketing": 0.13, "Operations": 0.17,
}
JOB_LEVELS = ["Junior", "Mid", "Senior", "Lead", "Manager"]
JOB_LEVEL_W = [0.30, 0.30, 0.20, 0.12, 0.08]

rows = []
for eid in range(1, N + 1):
    dept = np.random.choice(list(DEPARTMENTS.keys()), p=list(DEPARTMENTS.values()))
    level = np.random.choice(JOB_LEVELS, p=JOB_LEVEL_W)
    age = int(np.clip(np.random.normal(34, 9), 21, 60))
    tenure_years = round(min(np.random.exponential(3.2), age - 20), 1)
    tenure_years = max(tenure_years, 0.1)

    base_salary = {"Junior": 35000, "Mid": 55000, "Senior": 80000, "Lead": 105000, "Manager": 130000}[level]
    dept_mult = {"Engineering": 1.15, "Sales": 1.0, "Finance": 1.05, "HR": 0.9, "Marketing": 0.95, "Operations": 0.9}[dept]
    salary = round(base_salary * dept_mult * np.random.uniform(0.9, 1.1), -2)

    satisfaction = int(np.clip(np.random.normal(3.4, 1.0), 1, 5))
    work_life_balance = int(np.clip(np.random.normal(3.2, 1.0), 1, 5))
    overtime = np.random.choice(["Yes", "No"], p=[0.28, 0.72])

    # Attrition probability driven by satisfaction, tenure, overtime, salary vs dept avg
    attr_prob = 0.06
    if satisfaction <= 2: attr_prob += 0.28
    if tenure_years < 1: attr_prob += 0.15
    if overtime == "Yes": attr_prob += 0.10
    if work_life_balance <= 2: attr_prob += 0.12
    if level == "Junior": attr_prob += 0.08
    attr_prob = float(np.clip(attr_prob, 0.02, 0.85))
    attrition = np.random.choice(["Yes", "No"], p=[attr_prob, 1 - attr_prob])

    rows.append({
        "employee_id": eid,
        "employee_name": fake.name(),
        "department": dept,
        "job_level": level,
        "age": age,
        "gender": np.random.choice(["Male", "Female"]),
        "tenure_years": tenure_years,
        "monthly_salary": int(salary),
        "job_satisfaction": satisfaction,
        "work_life_balance": work_life_balance,
        "overtime": overtime,
        "hire_date": fake.date_between(datetime(2018,1,1), datetime(2024,12,31)),
        "attrition": attrition,
    })

df = pd.DataFrame(rows)
df.to_csv(f"{OUT}/employees.csv", index=False)
print(f"Generated {len(df)} employee records. Overall attrition rate: {(df['attrition']=='Yes').mean():.1%}")
