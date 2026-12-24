"""Reproducible analytical evidence from the public, invented finance lab.

This is not the Summit Ridge app dataset, an LLM, or Power BI engine execution.
The function accepts an explicit structured question and an independently supplied
authorized entity scope (simulated only). Unknown/unauthorized requests fail closed.
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from datetime import date
import csv
import json
import sys

BASE = Path(__file__).resolve().parent
ENTITIES = frozenset(("North", "South"))
SCENARIOS = frozenset(("Actual", "Budget", "Forecast"))
METRICS = frozenset(("revenue", "cost", "gross_profit", "gross_margin_pct"))
VERSION = "finance-lab-v1"

def rows():
    with (BASE / "data" / "Ledger.csv").open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def decimal_string(value, places="0.01"):
    return str(value.quantize(Decimal(places), rounding=ROUND_HALF_UP))

def margin(revenue, cost):
    return None if revenue == 0 else (revenue - cost) / revenue * 100

def calculate(ledger, period, scope, scenario):
    matching = [r for r in ledger if r["Date"] == period and r["Entity"] in scope and r["Scenario"] == scenario]
    # A missing account/entity is not a zero and may not be aggregated into a partial result.
    keys = {(r["Entity"], r["AccountKey"]) for r in matching}
    expected = {(e, a) for e in scope for a in ("R001", "C001")}
    if keys != expected or len(matching) != len(expected):
        return None
    amounts = {k: sum((Decimal(r["Amount"]) for r in matching if r["AccountKey"] == k), Decimal(0)) for k in ("R001", "C001")}
    return amounts["R001"], amounts["C001"]

def answer(request, authorized_entities, ledger=None):
    """Evaluate only the explicitly allowed question contract. Never derive authorization from a request."""
    if not isinstance(request, dict) or set(request) != {"metric", "period", "scenario", "scope"}:
        return {"status": "unsupported", "reason": "Specify metric, period, scenario and scope."}
    metric, period, scenario, selection = (request[k] for k in ("metric", "period", "scenario", "scope"))
    if not all(isinstance(v, str) for v in (metric, period, scenario, selection)):
        return {"status": "unsupported", "reason": "Invalid request types."}
    if metric not in METRICS or scenario not in SCENARIOS or selection not in ENTITIES | {"All"}:
        return {"status": "unsupported", "reason": "Question is outside the published contract."}
    try:
        dt = date.fromisoformat(period)
        from calendar import monthrange
        if dt.isoformat() != period or dt.day != monthrange(dt.year, dt.month)[1] or not 2024 <= dt.year <= 2025:
            raise ValueError
    except ValueError:
        return {"status": "unsupported", "reason": "Use a month-end date in the supplied calendar (2024–2025)."}
    scope = ENTITIES if selection == "All" else frozenset((selection,))
    if not scope.issubset(frozenset(authorized_entities) & ENTITIES):
        return {"status": "denied", "reason": "Requested scope is not authorized."}
    result = calculate(rows() if ledger is None else ledger, period, scope, scenario)
    if result is None:
        return {"status": "unavailable", "reason": "No complete recorded result; do not substitute zero or partial totals."}
    revenue, cost = result
    value = {"revenue": revenue, "cost": cost, "gross_profit": revenue - cost, "gross_margin_pct": margin(revenue, cost)}[metric]
    if value is None:
        return {"status": "unavailable", "reason": "Undefined ratio (zero revenue)."}
    return {
        "status": "answered", "value": decimal_string(value), "unit": "%" if metric == "gross_margin_pct" else "synthetic currency",
        "metric": metric, "period": period, "scenario": scenario, "scope": selection,
        "source": "data/Ledger.csv", "contract": VERSION
    }

def scenario_result(revenue, cost, revenue_change_pct, cost_change_pct):
    r = revenue * (Decimal(1) + Decimal(revenue_change_pct) / 100)
    c = cost * (Decimal(1) + Decimal(cost_change_pct) / 100)
    m = margin(r, c)
    before = margin(revenue, cost)
    return {"revenue_change_pct": revenue_change_pct, "cost_change_pct": cost_change_pct,
            "revenue": decimal_string(r), "cost": decimal_string(c), "gross_profit": decimal_string(r-c),
            "gross_margin_pct": None if m is None else decimal_string(m),
            "margin_delta_pp": None if m is None or before is None else decimal_string(m-before)}

def evidence():
    ledger = rows()
    scope = ENTITIES
    period = "2025-06-30"
    baseline = calculate(ledger, period, scope, "Actual")
    assert baseline is not None
    revenue, cost = baseline
    scopes = {}
    for name in ("All", "North", "South"):
        r, c = calculate(ledger, period, ENTITIES if name == "All" else {name}, "Actual")
        scopes[name] = {"revenue": decimal_string(r), "cost": decimal_string(c), "gross_profit": decimal_string(r-c), "gross_margin_pct": decimal_string(margin(r,c))}
    return {"contract": VERSION, "source": "data/Ledger.csv", "scope": "All", "period": period, "scenario": "Actual",
            "currency": "synthetic currency", "baseline": scopes["All"], "breakdown": scopes,
            "scenarios": [scenario_result(revenue,cost,0,0),scenario_result(revenue,cost,5,2),scenario_result(revenue,cost,-5,2)],
            "notes": "Independent arithmetic from invented ledger; not a live model or Summit Ridge reporting data."}

if __name__ == "__main__":
    output = BASE / "defensibility_results.json"
    calculated = evidence()
    if "--write" in sys.argv:
        output.write_text(json.dumps(calculated, indent=2) + "\n", encoding="utf-8")
    else:
        assert json.loads(output.read_text(encoding="utf-8")) == calculated, "Evidence changed: review assumptions and expected results."
    print("PASS: finance lab scope, baseline, and sensitivity evidence")
