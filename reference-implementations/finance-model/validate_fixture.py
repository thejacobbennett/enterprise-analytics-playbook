# Jacob Bennett - Enterprise Analytics Playbook
from pathlib import Path
from datetime import date
import csv, json, math

BASE = Path(__file__).resolve().parent

def read(name):
    with (BASE / "data" / (name + ".csv")).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

def unique(rows, keys):
    values = [tuple(r[k] for k in keys) for r in rows]
    assert len(set(values)) == len(values), "Duplicate grain: " + str(keys)

dates, accounts, entities, scenarios = [read(x) for x in ("Date","Account","Entity","Scenario")]
ledger, snaps = read("Ledger"), read("BalanceSnapshot")
for rows, keys in [(dates,["Date"]),(accounts,["AccountKey"]),(entities,["Entity"]),(scenarios,["Scenario"]),(ledger,["Date","Entity","Scenario","AccountKey"]),(snaps,["Date","Entity"])]: unique(rows,keys)
allowed = {"Date":{r["Date"] for r in dates}, "Entity":{r["Entity"] for r in entities}, "AccountKey":{r["AccountKey"] for r in accounts}, "Scenario":{r["Scenario"] for r in scenarios}}
for row in ledger:
    assert all(row[k] in values for k,values in allowed.items())
    assert row["Scenario"] != "Actual" or row["Date"] <= "2025-06-30"
for row in snaps:
    assert row["Date"] in allowed["Date"] and row["Entity"] in allowed["Entity"]
for e in allowed["Entity"]:
    series = sorted((r for r in snaps if r["Entity"]==e),key=lambda r:r["Date"])
    for prior, now in zip(series,series[1:]): assert int(now["Cash"])-int(prior["Cash"]) == int(now["CashMovement"])

def amount(scenario, account, start, end, entity=None, field="Amount"):
    matched = [int(r[field]) for r in ledger if r["Scenario"]==scenario and r["AccountKey"]==account and start <= r["Date"] <= end and (entity is None or r["Entity"]==entity)]
    return sum(matched) if matched else None

def snap(d, field="Cash"):
    matched = [int(r[field]) for r in snaps if r["Date"] == d]
    return sum(matched) if matched else None

june = "2025-06-30"; may = "2025-05-31"
a = amount("Actual","R001",june,june); b = amount("Budget","R001",june,june); c = amount("Actual","C001",june,june)
assert a is not None and b and c is not None
expected = {
    "context":"All entities; June 2025; synthetic currency; unless stated otherwise",
    "Actual Revenue":a, "Actual Cost":c, "Actual Gross Profit":a-c,
    "Budget Revenue":b, "Budget Gross Profit":b-amount("Budget","C001",june,june),
    "Revenue Variance":a-b, "Revenue Variance Pct":(a-b)/abs(b),
    "Revenue YTD":amount("Actual","R001","2025-01-01",june),
    "Revenue QTD":amount("Actual","R001","2025-04-01",june),
    "Revenue Rolling 12":amount("Actual","R001","2024-07-01",june),
    "Revenue Prior Year Month":amount("Actual","R001","2024-06-01","2024-06-30"),
    "Gross Margin Pct":(a-c)/a,
    "Revenue Per Unit":a/amount("Actual","R001",june,june,field="Quantity"),
    "Cash Opening":snap(may), "Cash Closing":snap(june),
    "Cash Reconciliation Gap":snap(june)-snap(may)-snap(june,"CashMovement"),
    "July Actual Revenue": amount("Actual","R001","2025-07-31","2025-07-31"),
    "July Outlook": amount("Forecast","R001","2025-07-31","2025-07-31"),
    "Full 2025 Outlook": amount("Actual","R001","2025-01-01",june) + amount("Forecast","R001","2025-07-01","2025-12-31"),
    "January 2024 Opening":snap("2023-12-31"),
    "July 2025 Closing":snap("2025-07-31"),
    "North Revenue Share June": amount("Actual","R001",june,june,"North")/a,
    "South Revenue Rank June":1
}
assert expected["Cash Reconciliation Gap"]==0 and expected["July Actual Revenue"] is None and expected["January 2024 Opening"] is None
out = BASE / "expected_results.json"
if "--write" in __import__("sys").argv: out.write_text(json.dumps(expected,indent=2)+"\n")
else:
    assert json.loads(out.read_text()) == expected, "Expected results changed: review fixture and regenerate deliberately"
print("PASS: synthetic dimension/fact grain, references, snapshot reconciliation, cutoff and expected results")
