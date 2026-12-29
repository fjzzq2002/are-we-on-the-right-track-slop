#!/usr/bin/env python3
"""Print the results as text: average chance met per model and grader, and how far the graders agree.

  python3 summarize.py                                              the published grades
  python3 summarize.py --key my-data/criteria_key.csv my-grades/*.csv    your own
"""
import argparse, csv, pathlib
from statistics import mean

ROOT = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--key", type=pathlib.Path, default=ROOT / "data" / "criteria_key.csv")
ap.add_argument("grades", nargs="*", type=pathlib.Path, default=[ROOT / "grades" / f"{g}.csv" for g in ("opus-5.6", "fable-5.2", "gpt-6.3-astra")])
a = ap.parse_args()

read = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8-sig")))
key = {r["blind_id"]: r for r in read(a.key)}
G = {p.stem: {r["id"].zfill(3): r for r in read(p)} for p in a.grades}
for g, rows in G.items():
    assert set(rows) == set(key), f"{g}: ids do not match the key"
pct = lambda g, ids: 100 * mean(float(G[g][i]["confidence"]) for i in ids)

models = sorted({(r["release_date"], r["model"]) for r in key.values()})
print(f"{'average chance met, %':24}" + "".join(f"{g:>16}" for g in G) + f"{'mean':>8}")
for date, m in models + [("", "all signs")]:
    ids = [i for i in key if m in (key[i]["model"], "all signs")]
    v = [pct(g, ids) for g in G]
    print(f"{date:12}{m:12}" + "".join(f"{x:16.1f}" for x in v) + f"{mean(v):8.1f}")
print()
for col in ("likely_met", "clearly_met"):
    yes = {g: {i for i in key if G[g][i][col].strip().lower() == "yes"} for g in G}
    print(f"{col}: " + ", ".join(f"{g} {len(y)}" for g, y in yes.items()) + f"; all agree on {sum(len({i in y for y in yes.values()}) == 1 for i in key)} of {len(key)}")
