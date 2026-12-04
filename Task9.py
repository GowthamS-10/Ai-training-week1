from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Read employees.csv from the same folder as this script
folder = Path(__file__).parent
employees = pd.read_csv(folder / "employees.csv")
charts_folder = folder / "charts"
charts_folder.mkdir(exist_ok=True)

# 1. Average salary by department
average_salary = employees.groupby("department")["salary"].mean()

fig, ax = plt.subplots()
bars = ax.bar(average_salary.index, average_salary.values)
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average Salary")
ax.bar_label(bars, fmt="%.0f")
fig.tight_layout()
fig.savefig(charts_folder / "average_salary_by_department.png")
plt.close(fig)

# 2. Salary histogram
fig, ax = plt.subplots()
ax.hist(employees["salary"], bins=5, edgecolor="black")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary")
ax.set_ylabel("Number of Employees")
fig.tight_layout()
fig.savefig(charts_folder / "salary_histogram.png")
plt.close(fig)

# 3. Employee ID vs salary, colored by department
fig, ax = plt.subplots()
for department, group in employees.groupby("department"):
    ax.scatter(group["id"], group["salary"], label=department)

ax.set_title("Employee ID vs Salary by Department")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary")
ax.legend(title="Department")
fig.tight_layout()
fig.savefig(charts_folder / "id_vs_salary.png")
plt.close(fig)

# 4. Monthly sales line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

fig, ax = plt.subplots()
ax.plot(months, sales, marker="o")
ax.set_title("Monthly Sales")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
fig.tight_layout()
fig.savefig(charts_folder / "monthly_sales.png")
plt.close(fig)

print(f"Saved all four charts to: {charts_folder}")