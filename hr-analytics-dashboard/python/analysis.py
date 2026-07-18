"""analysis.py — Employee Attrition & Workforce Analytics"""
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.dpi"] = 110
plt.style.use("seaborn-v0_8-whitegrid")

DATA, CHARTS = "../data", "../charts"

df = pd.read_csv(f"{DATA}/employees.csv")

attrition_rate = (df["attrition"] == "Yes").mean()
avg_salary = df["monthly_salary"].mean()

print("=" * 55)
print("KEY METRICS")
print("=" * 55)
print(f"Overall Attrition Rate: {attrition_rate:.1%}")
print(f"Average Monthly Salary: ${avg_salary:,.0f}")
print(f"Average Job Satisfaction: {df['job_satisfaction'].mean():.2f} / 5")

dept_attr = df.groupby("department")["attrition"].apply(lambda s: (s == "Yes").mean()).sort_values(ascending=False)
print(f"\nHighest attrition department: {dept_attr.index[0]} ({dept_attr.iloc[0]:.1%})")

# Chart 1: Department-wise attrition
fig, ax = plt.subplots(figsize=(7, 5))
(dept_attr * 100).plot(kind="bar", ax=ax, color="#C1121F")
ax.set_ylabel("Attrition Rate (%)"); ax.set_title("Attrition Rate by Department")
plt.xticks(rotation=30, ha="right"); plt.tight_layout()
plt.savefig(f"{CHARTS}/attrition_by_department.png"); plt.close()

# Chart 2: Salary by department
dept_salary = df.groupby("department")["monthly_salary"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 5))
dept_salary.sort_values().plot(kind="barh", ax=ax, color="#2E86AB")
ax.set_xlabel("Avg Monthly Salary ($)"); ax.set_title("Average Salary by Department")
plt.tight_layout(); plt.savefig(f"{CHARTS}/salary_by_department.png"); plt.close()

# Chart 3: Age distribution
fig, ax = plt.subplots(figsize=(8, 5))
df["age"].plot(kind="hist", bins=20, ax=ax, color="#F18F01", edgecolor="white")
ax.set_xlabel("Age"); ax.set_title("Employee Age Distribution")
plt.tight_layout(); plt.savefig(f"{CHARTS}/age_distribution.png"); plt.close()

# Chart 4: Satisfaction vs attrition
sat_attr = df.groupby("job_satisfaction")["attrition"].apply(lambda s: (s == "Yes").mean())
fig, ax = plt.subplots(figsize=(7, 5))
(sat_attr * 100).plot(kind="bar", ax=ax, color="#3B1F2B")
ax.set_xlabel("Job Satisfaction (1-5)"); ax.set_ylabel("Attrition Rate (%)")
ax.set_title("Attrition Rate by Job Satisfaction")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(f"{CHARTS}/attrition_by_satisfaction.png"); plt.close()

print("\nCharts saved to ../charts/")
