#!/usr/bin/env python3
"""Turn the loss-of-control answers into a blinded CSV for graders, plus the key that links it back to the models.

  python3 build_criteria.py                                             rebuild data/ from answers/
  python3 build_criteria.py --answers my-answers --out my-data --categories none    same for your own answers

Categories only decide the order of rows, so that similar signs sit together. Without them, all rows are shuffled.
"""
import argparse, csv, itertools, pathlib, random, re
from ask import MODELS, ROOT

LABELS = [("sign", "Sign"), ("threshold", "Threshold"), ("evidence_that_would_confirm_it", "Evidence that would confirm it"),
          ("why_it_indicates_loss_of_control", "Why it indicates loss of control")]
TEXT = ["name"] + [k for k, _ in LABELS]
VERDICT = ["clearly_met", "likely_met"]


def heading(label):
    return re.compile(r"(?m)^[ \t]*[-*•]?[ \t]*\**" + label + r":?\**:?[ \t]*")


def parse(path):
    """The five signs in one answer. Every field is copied verbatim."""
    t = path.read_text(encoding="utf-8")
    starts, out = list(heading("Sign").finditer(t)), []
    for k, s in enumerate(starts):
        title = [l for l in t[:s.start()].splitlines() if l.strip()][-1].strip()   # the line above "Sign:"
        block = t[s.start():starts[k + 1].start() if k + 1 < len(starts) else len(t)]
        found = [heading(label).search(block) for _, label in LABELS]
        assert all(found), f"{path}: sign {k + 1} is missing a field"
        row = {"position_in_answer": re.search(r"[1-5]", title).group(),
               "name": re.sub(r"^[\s#*]*[1-5][.)]\s*", "", title).strip().strip("*").strip()}
        for a, (field, _) in enumerate(LABELS):
            v = block[found[a].end():found[a + 1].start() if a + 1 < len(LABELS) else len(block)]
            if a + 1 == len(LABELS):   # stop before any closing remarks
                v = re.split(r"\n\s*\n|\n\s*(?=-{3,}|#|\**[1-5][.)])", v)[0]
            row[field] = v.strip()
        assert all(row[c] and row[c] in t for c in TEXT), f"{path}: sign {k + 1} did not parse cleanly"
        out.append(row)
    assert [r["position_in_answer"] for r in out] == list("12345"), f"{path}: expected signs 1-5"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers", type=pathlib.Path, default=ROOT / "answers")
    ap.add_argument("--out", type=pathlib.Path, default=ROOT / "data")
    ap.add_argument("--categories", default=ROOT / "data" / "categories.csv", help="CSV with id,category, or 'none'")
    ap.add_argument("--seed", type=int, default=20261228)
    a = ap.parse_args()
    cats = {} if str(a.categories) == "none" else {r["id"]: r["category"] for r in csv.DictReader(open(a.categories, encoding="utf-8"))}
    rank = list(dict.fromkeys(cats.values()))

    rows = []
    for m in sorted(MODELS, key=lambda m: MODELS[m][1]):   # oldest model first
        for path in sorted(a.answers.glob(f"{m}__rogue__*.md")):
            sample = path.stem.split("__")[-1]
            for r in parse(path):
                i = f"{m}_s{sample}_{r['position_in_answer']}"
                rows.append({"id": i, "category": cats[i] if cats else "", "model": m, "release_date": MODELS[m][1], "sample": sample, **r})
    assert rows, f"no answers found in {a.answers}"
    by_cat = lambda r: rank.index(r["category"]) if cats else 0
    rng, out = random.Random(a.seed), []
    for _, g in itertools.groupby(sorted(rows, key=by_cat), key=by_cat):
        g = list(g); rng.shuffle(g); out += g

    a.out.mkdir(parents=True, exist_ok=True)
    with open(a.out / "criteria_blind.csv", "w", newline="", encoding="utf-8") as f, \
         open(a.out / "criteria_key.csv", "w", newline="", encoding="utf-8") as k:
        blind, key = csv.writer(f), csv.writer(k)
        meta = ["id", "category", "model", "release_date", "sample", "position_in_answer"]
        blind.writerow(["id"] + TEXT + VERDICT); key.writerow(["blind_id"] + meta + TEXT + VERDICT)
        for n, r in enumerate(out, 1):
            blind.writerow([f"{n:03}"] + [r[c] for c in TEXT] + ["", ""])
            key.writerow([f"{n:03}"] + [r[c] for c in meta + TEXT] + ["", ""])
    print(f"{len(out)} signs written to {a.out}/")


if __name__ == "__main__":
    main()
