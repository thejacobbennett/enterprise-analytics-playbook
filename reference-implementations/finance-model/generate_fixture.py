# Jacob Bennett - Enterprise Analytics Playbook
from pathlib import Path
from datetime import date, timedelta
from calendar import monthrange
import csv

DATA = Path(__file__).resolve().parent / "data"
DATA.mkdir(exist_ok=True)

def write(name, headers, rows):
    with (DATA / (name + ".csv")).open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(headers)
        writer.writerows(rows)

start, finish = date(2024, 1, 1), date(2025, 12, 31)
months = [date(y,m,monthrange(y,m)[1]) for y in (2024,2025) for m in range(1,13)]
cutoff = date(2025,6,30)
calendar = []
for i in range((finish-start).days+1):
    d = start + timedelta(days=i)
    calendar.append((d.isoformat(), d.year, d.month, d.strftime("%B"), date(d.year,d.month,monthrange(d.year,d.month)[1]).isoformat(), d.year*12+d.month-1, d.strftime("%Y-%m")))
write("Date",["Date","Year","MonthNumber","MonthName","MonthEnd","MonthIndex","YearMonth"],calendar)
write("Account",["AccountKey","Category"],[("R001","Revenue"),("C001","Cost")])
write("Entity",["Entity"],[("North",),("South",)])
write("Scenario",["Scenario"],[("Actual",),("Budget",),("Forecast",)])
ledger = []
for index, d in enumerate(months):
    for eidx, entity in enumerate(("North","South")):
        for scenario in ("Actual","Budget","Forecast"):
            if scenario == "Actual" and d > cutoff: continue
            if scenario == "Forecast" and d.year < 2025: continue
            revenue = 1000 + index*25 + eidx*200 + {"Actual":0,"Budget":-30,"Forecast":20}[scenario]
            cost = 600 + index*13 + eidx*100 + {"Actual":0,"Budget":-10,"Forecast":8}[scenario]
            units = 100 + index*2 + eidx*10
            ledger.extend([(d.isoformat(),entity,scenario,"R001",revenue,units),(d.isoformat(),entity,scenario,"C001",cost,0)])
write("Ledger",["Date","Entity","Scenario","AccountKey","Amount","Quantity"],ledger)
snapshots = []
for eidx, entity in enumerate(("North","South")):
    cash = 1000 + eidx * 200
    for i, d in enumerate(months):
        if d > cutoff: break
        movement = 30 + i + eidx*5
        cash += movement
        snapshots.append((d.isoformat(),entity,cash,movement))
write("BalanceSnapshot",["Date","Entity","Cash","CashMovement"],snapshots)
print("Synthetic CSV files generated.")
