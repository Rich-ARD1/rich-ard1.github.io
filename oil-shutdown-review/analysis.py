"""Finds, prices and replays the big output drops at five Nigerian export terminals.
Run from this folder: python analysis.py   (needs numpy and pandas)
Writes data/drops.csv and data/rule_test.csv, and prints the comparison of fixes.
Deferred means not produced on time. Most of that oil is still in the ground."""
import numpy as np, pandas as pd

START, END, CAP = 0.85, 0.90, 12   # the main rules: a drop starts below 85% of usual, ends at 90%, capped at 12 months
out = pd.read_csv("data/terminal_output.csv")
price = pd.read_csv("data/brent_monthly.csv").usd_per_barrel.values
months, days = out.month.values, out.days.values
names = {c: c.replace("_thousand_bpd", "").replace("_", " ").title() for c in out.columns[2:]}


def usual(history):
    """Middle value of the better half of the last 12 normal months."""
    last = sorted(history[-12:])
    return float(np.median(last[len(last) // 2:]))


def find_drops(x, start=START, end=END, cap=CAP):
    drops, current, normal = [], None, []
    for i, value in enumerate(x):
        base = usual(normal) if normal else value
        if current and i - current["start"] >= cap:      # no recovery in a year: accept the lower level
            drops.append({**current, "end": i - 1, "recovered": "no"})
            current, normal = None, [v for v in x[max(0, i - 6):i] if v == v]
            base = usual(normal)
        if value != value:                               # missing month
            continue
        if current:
            if value >= end * current["usual"]:
                drops.append({**current, "end": i - 1, "recovered": "yes"})
                current = None
                normal.append(value)
        elif normal and value < start * base:
            current = {"start": i, "usual": base}
        else:
            normal.append(value)
    if current:
        drops.append({**current, "end": len(x) - 1, "recovered": "ongoing"})
    return drops


rows, deferred = [], {}
for col, name in names.items():
    x = out[col].values.astype(float)
    for d in find_drops(x):
        idx = [i for i in range(d["start"], d["end"] + 1) if x[i] == x[i]]
        gap = np.array([max(0, d["usual"] - x[i]) for i in idx])
        deferred.setdefault(name, []).append((d["usual"], idx, gap))
        rows.append(dict(terminal=name, first_month=months[d["start"]], last_month=months[d["end"]],
                         usual_thousand_bpd=round(d["usual"], 1), lowest_share=round(min(x[i] for i in idx) / d["usual"], 2),
                         million_barrels_deferred=round((gap * days[idx]).sum() / 1e3, 1),
                         value_usd_billion=round((gap * days[idx] * price[idx]).sum() / 1e6, 2), recovered=d["recovered"]))
drops = pd.DataFrame(rows).sort_values("value_usd_billion", ascending=False)
drops.to_csv("data/drops.csv", index=False)
print(f"{len(drops)} drops, about {drops.million_barrels_deferred.sum():.0f} million barrels, about ${drops.value_usd_billion.sum():.0f} billion")

TANK, ROUTE, WELLS = 1000, 50, 10   # thousand barrels, thousand barrels a day, wells at 1,000 barrels a day each
for name, ds in deferred.items():
    total = tank = route = 0
    running = np.ones(len(out))
    for base, idx, gap in ds:
        vol = gap * days[idx]
        total += vol.sum()
        tank += min(TANK, vol.sum())                     # a tank fills once per drop
        route += (np.minimum(ROUTE, gap) * days[idx]).sum()
        running[idx] = 1 - gap / base                    # wells stop when their terminal stops
    wells = (WELLS * 0.85 ** (np.arange(len(out)) / 12) * days * running).sum()
    print(f"{name:10s} deferred {total/1e3:5.1f}m | tank keeps {tank/total:4.0%} | route keeps {route/total:4.0%} | ten wells add {wells/1e3:4.1f}m")

# Does the finding depend on the rules? Repeat everything with looser and stricter ones.
tests = []
for start, end, cap in [(.90, .95, 12), (.85, .90, 12), (.85, .90, 6), (.85, .90, 18), (.80, .85, 12), (.75, .85, 12)]:
    count = barrels = value = 0
    row = dict(drop_starts_below=start, drop_ends_at=end, months_cap=cap)
    shares = {}
    for col, name in names.items():
        x = out[col].values.astype(float)
        total = tank = route = 0
        for d in find_drops(x, start, end, cap):
            idx = [i for i in range(d["start"], d["end"] + 1) if x[i] == x[i]]
            gap = np.array([max(0, d["usual"] - x[i]) for i in idx])
            vol = gap * days[idx]
            count += 1
            total += vol.sum()
            value += (vol * price[idx]).sum()
            tank += min(TANK, vol.sum())
            route += (np.minimum(ROUTE, gap) * days[idx]).sum()
        barrels += total
        if total:
            shares[name + "_tank_keeps"] = round(tank / total, 2)
            shares[name + "_route_keeps"] = round(route / total, 2)
    tests.append({**row, "drops": count, "million_barrels_deferred": round(barrels / 1e3, 1),
                  "value_usd_billion": round(value / 1e6, 1), **shares})
tests = pd.DataFrame(tests)
tests.to_csv("data/rule_test.csv", index=False)
print(tests.iloc[:, :6].join(tests.filter(like="Forcados")).to_string(index=False))
