# Small Business Payroll & Timesheet Tracker

> Portfolio project. **All employee, client and pay data is synthetic.** It recreates the payroll workflow I automated for small service-provider businesses, without any real client data.

## Business problem
Small care and service businesses often receive staff hours as free-text chat or email messages. Someone types them into Excel, calculates weekend penalty rates by hand, updates the accounting system and creates payslips. It is slow, error-prone, and the owner cannot easily see whether each client's funded rate actually covers the wage cost.

## What I built
- **Data:** `data/employees.csv` (8 staff, roles, base rates) and `data/timesheets.csv` (~4 weeks of shifts by client and shift type).
- **Excel tracker:** `Payroll_Timesheet_Tracker.xlsx`
  - *Settings* - editable weekend multipliers, client billing rates and employer on-cost %.
  - *Timesheets* - one row per shift; rate, multiplier, gross pay and billed amount are looked up automatically (INDEX/MATCH).
  - *Payroll Summary* - choose a fortnight and get weekday/Saturday/Sunday hours, gross pay, on-costs and total cost per employee, ready to enter into the accounting system.
  - *Client Claim vs Cost* - hours, amount claimed, wage cost and margin % per client, with a chart.
- **Python:** `scripts/analysis.py` produces the same payroll summary and a payroll-ready CSV export.

## Related real-world work
In my role I also built a Python/Streamlit app that turns free-text hours messages into a reviewable table and a payroll-ready Excel export, plus SQL Server and Power BI reporting for claim-versus-cost margins.

## Skills shown
Payroll logic, INDEX/MATCH and SUMIFS modelling, small-business cost and margin analysis, pandas, process automation.
