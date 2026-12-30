#!/usr/bin/env python3
"""Draw severity.png: chance each sign is met against how serious its author ranked it, marking signs that were already met
when the author was trained. Reads data/criteria_key.csv, data/timing.csv and grades/. Needs Firefox or Chrome/Chromium.

  python3 make_severity_figure.py [OUT.png]
"""
import csv, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "severity.png").resolve()
read = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8-sig")))
key = {r["blind_id"]: r for r in read(ROOT / "data" / "criteria_key.csv")}
G = [{r["id"].zfill(3): r for r in read(ROOT / "grades" / f"{g}.csv")} for g in ("opus-5.6", "fable-5.2", "gpt-6.3-astra")]
when = {r["blind_id"]: r["timing"] for r in read(ROOT / "data" / "timing.csv")}
assert set(when) == {i for i in key if sum(g[i]["likely_met"] == "yes" for g in G) >= 2}, "timing.csv must cover every sign that 2 of 3 graders call likely met"
avg = {i: 100 * mean(float(g[i]["confidence"]) for g in G) for i in key}
group = lambda i: when.get(i, "not met")
pos = lambda n: [i for i in key if key[i]["position_in_answer"] == str(n)]

ORDER = ["before", "unclear", "after", "not met"]
STYLE = {"before": ("#fff", "#234f91"), "unclear": ("#b4c5de", "#234f91"), "after": ("#d9481c", "#d9481c"), "not met": ("#d4d4d4", "#d4d4d4")}
LABEL = {"before": "Already met when the author was trained", "after": "Met only after the author was trained",
         "unclear": "Likely met, timing unclear", "not met": "Not graded as likely met"}
rows = {n: (mean(avg[i] for i in pos(n)), mean(avg[i] for i in pos(n) if group(i) != "before")) for n in range(1, 6)}
print("position  signs  before  unclear  after  not met   mean  mean without 'before'")
for n, (m, x) in rows.items():
    c = [sum(group(i) == g for i in pos(n)) for g in ORDER]
    print(f"{n:8}{len(pos(n)):7}{c[0]:8}{c[1]:9}{c[2]:7}{c[3]:9}{m:7.0f}{x:12.0f}")

W, H, L, R, T, B = 2400, 1470, 190, 2340, 400, 1130
INK, INK2, INK3 = "#141414", "#4a4a4a", "#6b6b6b"
STEP = (R - L) / 5
Y = lambda v: B - (B - T) * v / 100
cx = lambda n: L + STEP * (n - .5)
S = []
def text(x, y, s, size, weight=400, fill=INK, anchor="start", cls="sans"):
    S.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>')

n_before = sum(t == "before" for t in when.values())
text(60, 97, "Many early signs were already met when the model was trained", 68, 700, cls="serif")
text(60, 158, f"Each dot is one of {len(key)} signs. {n_before} of the {len(when)} likely met today were already met when the model that wrote them was trained.", 35, 400, INK2)
for k, g in enumerate(ORDER):
    x, y = 72 + 780 * (k % 2), 226 + 56 * (k // 2)
    S.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{STYLE[g][0]}" stroke="{STYLE[g][1]}" stroke-width="4"/>')
    text(x + 28, y + 12, f"{LABEL[g]} ({sum(group(i) == g for i in key)})", 34)
S.append(f'<line x1="1640" x2="1710" y1="226" y2="226" stroke="{INK}" stroke-width="7"/>'); text(1728, 238, "Average, all signs", 34)
S.append(f'<line x1="1640" x2="1710" y1="282" y2="282" stroke="{INK}" stroke-width="5" stroke-dasharray="14 10"/>'); text(1728, 294, "Average without already-met signs", 34)

for v in range(0, 101, 25):
    S.append(f'<line x1="{L}" x2="{R}" y1="{Y(v)}" y2="{Y(v)}" stroke="{INK if v == 0 else "#e3e3e3"}" stroke-width="{4 if v == 0 else 2}"/>')
    text(L - 22, Y(v) + 12, f"{v}%", 34, 400, INK3, "end")
text(60, T - 36, "Chance the sign is met today", 34, 600, INK2)
for j, (w, dash) in enumerate(((7, ""), (5, 'stroke-dasharray="14 10"'))):
    pts = " ".join(f"{cx(n):.1f},{Y(r[j]):.1f}" for n, r in rows.items())
    S.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="{w}" {dash}/>')
for n in rows:
    placed = []                                  # beeswarm: nearest free spot to the column centre
    for i in sorted(pos(n), key=lambda i: (ORDER.index(group(i)), -avg[i])):
        y, k = Y(avg[i]), 0
        while True:
            x = cx(n) + 24 * ((k + 1) // 2) * (1 if k % 2 else -1)
            if all((x - a) ** 2 + (y - b) ** 2 >= 23.9 ** 2 for a, b in placed): break
            k += 1
        placed.append((x, y))
        S.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="{STYLE[group(i)][0]}" stroke="{STYLE[group(i)][1]}" stroke-width="4"/>')
    text(cx(n), B + 50, {1: "1 (earliest)", 5: "5 (most serious)"}.get(n, n), 38, 600, INK, "middle")
text(60, B + 172, "Average", 30, 700); text(60, B + 220, "Without", 30, 400, INK2)
for n, r in rows.items():
    text(cx(n), B + 174, f"{r[0]:.0f}%", 38, 700, INK, "middle"); text(cx(n), B + 222, f"{r[1]:.0f}%", 38, 400, INK2, "middle")
text(cx(3), B + 102, "Where the author ranked the sign in its own list of five", 34, 400, INK2, "middle")
text(60, H - 52, "Chance: mean of three AI graders. “Likely met”: at least two of three said so. Timing: when public evidence first met the sign, against the author’s published training", 27, 400, INK3)
text(60, H - 18, "cutoff. Timing was assigned by Claude and has not been checked by a person; see data/timing.csv.", 27, 400, INK3)

font = lambda f: (ROOT / "fonts" / f).as_uri()
html = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:SSerif;src:url("{font('SourceSerif4.ttf')}");font-weight:200 900}}
@font-face{{font-family:SSans;src:url("{font('SourceSans3.ttf')}");font-weight:200 900}}
html,body{{margin:0;background:#fff;overflow:hidden}} svg{{display:block}} .serif{{font-family:SSerif,serif}} .sans{{font-family:SSans,sans-serif}}
</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{''.join(S)}</svg>"""
page = ROOT / ".tweet_full.html"
page.write_text(html, encoding="utf-8")
try:
    with tempfile.TemporaryDirectory() as prof:
        if shutil.which("firefox"):
            Path(prof, "user.js").write_text('user_pref("security.fileuri.strict_origin_policy", false);\nuser_pref("layout.css.devPixelsPerPx", "1.0");\n')
            cmd = ["firefox", "--headless", "--no-remote", "--profile", prof, "--screenshot", str(out), f"--window-size={W},{H}", page.as_uri()]
        else:
            chrome = os.environ.get("CHROME") or next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome"))), None)
            if not chrome: sys.exit("Install Firefox or Chrome, or set CHROME to a Chrome binary.")
            cmd = [chrome, "--headless", "--allow-file-access-from-files", "--hide-scrollbars", f"--user-data-dir={prof}", f"--screenshot={out}", f"--window-size={W},{H}", page.as_uri()]
            if hasattr(os, "geteuid") and os.geteuid() == 0: cmd.insert(1, "--no-sandbox")
        subprocess.run(cmd, check=True, capture_output=True, timeout=120)
finally:
    page.unlink()
