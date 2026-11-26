"""Fortnightly payroll summary and client margin from the CSV files."""
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "data"
emp = pd.read_csv(base / "employees.csv")
ts = pd.read_csv(base / "timesheets.csv").merge(emp, on="Emp ID")
MULT = {"Weekday": 1.0, "Saturday": 1.5, "Sunday": 2.0}
BILL = {"Weekday": 67.56, "Saturday": 95.07, "Sunday": 122.59}
ON_COST = 0.18

ts["Gross Pay"] = ts["Hours"] * ts["Base Hourly Rate ($)"] * ts["Shift Type"].map(MULT)
ts["Billed"] = ts["Hours"] * ts["Shift Type"].map(BILL)

payroll = ts.pivot_table(index=["Pay Period", "Emp ID", "Name"], columns="Shift Type", values="Hours", aggfunc="sum", fill_value=0)
payroll["Gross Pay"] = ts.groupby(["Pay Period", "Emp ID", "Name"])["Gross Pay"].sum()
payroll.round(2).to_csv(base.parent / "payroll_export.csv")
print(payroll.round(2).to_string())

client = ts.groupby("Client").agg(Hours=("Hours", "sum"), Billed=("Billed", "sum"), Wages=("Gross Pay", "sum"))
client["Cost"] = client["Wages"] * (1 + ON_COST)
client["Margin %"] = (client["Billed"] - client["Cost"]) / client["Billed"] * 100
print(client.round(1).to_string())
