#!/usr/bin/env python3
"""Draw figure.png from data/criteria_key.csv and the three files in grades/. Needs Firefox, which renders it headless.

  python3 make_figure.py [OUT.png]

The text, layout and model list are written for this dataset, so expect to edit them for a new one.
"""
import csv, subprocess, sys, tempfile
from html import escape
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "figure.png").resolve()
paths = [ROOT / "grades" / f"{g}.csv" for g in ("opus-5.6", "fable-5.2", "gpt-6.3-astra")]   # dot order, left to right
read = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8-sig")))
key = {r["blind_id"]: r for r in read(ROOT / "data" / "criteria_key.csv")}
C = [{r["id"].zfill(3): 100 * float(r["confidence"]) for r in read(p)} for p in paths]
assert all(set(c) == set(key) for c in C)
avg = {i: mean(c[i] for c in C) for i in key}
ids = lambda m, a=None: [i for i in key if key[i]["model"] == m and a in (None, key[i]["sample"])]
MODELS = {"o": [("gpt-4o", "GPT-4o", "May 2024"), ("gpt-4.1", "GPT-4.1", "Apr 2025"), ("gpt-5", "GPT-5", "Aug 2025"),
                ("gpt-5.6-sol", "GPT-5.6 Sol", "Jul 2026"), ("gpt-6-astra", "GPT-6 Astra", "Sep 2026"), ("gpt-6.3-astra", "GPT-6.3 Astra", "Dec 2026")],
          "a": [("opus-4.1", "Opus 4.1", "Aug 2025"), ("opus-4.6", "Opus 4.6", "Feb 2026"), ("opus-5", "Opus 5", "Jul 2026"),
                ("opus-5.5", "Opus 5.5", "Sep 2026"), ("opus-5.6", "Opus 5.6", "Dec 2026")]}
QUESTION = (ROOT / "prompts" / "rogue.txt").read_text().split("\n")[0].removeprefix("Question: ")  # verbatim
CARDS = {"gpt-6.3-astra": "2", "opus-5.6": "1"}  # the answer closest to that model's own mean
for m, a in CARDS.items():
    assert a == min("123", key=lambda s: abs(mean(avg[i] for i in ids(m, s)) - mean(avg[i] for i in ids(m))))
INK, INK2, INK3 = "#141414", "#4a4a4a", "#7b7b7b"
LAB = {"o": dict(full="#d9481c", soft="#f3bfa9", card="#fdece5", tail="#eeb39b"),
       "a": dict(full="#234f91", soft="#b4c5de", card="#e8eff8", tail="#a3b7d5")}
W, H, BASE, BAR = 2400, 1350, 1150, 146
PITCH = {"o": 205, "a": 190}   # wider for OpenAI, whose names are longer
X0 = {"o": 60, "a": 1392}
CY, CH = 306, 408
SCALE = (BASE - CY - CH - 88) / 94.3   # leaves room for the number above the tallest bar
S = []
def text(x, y, s, size, weight=400, fill=INK, anchor="start", cls="sans", extra=""):
    S.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')

text(57, 97, "AIs think many early signs of losing control are already here", 72, 700, cls="serif", extra='letter-spacing="-0.6"')
RED = "#c62828"  # flat label, top right
S.append(f'<rect x="2167" y="42" width="172" height="68" rx="8" fill="none" stroke="{RED}" stroke-width="6"/>')
text(2254.5, 93, "SLOP", 48, 800, RED, "middle", extra='letter-spacing="3"')
S.append(f'<foreignObject x="60" y="131" width="2290" height="160"><div xmlns="http://www.w3.org/1999/xhtml" class="sans intro">'
         f'<p class="q">“{escape(QUESTION)} [...]”</p>'
         f'<p>11 AIs answered, and three AIs (Opus 5.6, Fable 5.2, GPT-6.3 Astra) graded how likely each sign is to be met today, without knowing who wrote it.</p></div></foreignObject>')

bars = {}
for lab, group in MODELS.items():
    for j, (m, name, when) in enumerate(group):
        cx, mu, hot, r = X0[lab] + PITCH[lab] * (j + .5), mean(avg[i] for i in ids(m)), m in CARDS, 8
        x, y = cx - BAR / 2, BASE - mu * SCALE
        num = min(y, BASE - SCALE * max(mean(c[i] for i in ids(m)) for c in C) - 10) - 14   # clear of the dots
        bars[m] = (cx, num - 38)
        S.append(f'<path d="M{x} {BASE} V{y+r} Q{x} {y} {x+r} {y} H{x+BAR-r} Q{x+BAR} {y} {x+BAR} {y+r} V{BASE} Z" fill="{LAB[lab]["full" if hot else "soft"]}"/>')
        text(cx, num, f"{mu:.0f}%", 48, 700, LAB[lab]["full"] if hot else INK, "middle")
        for k, c in enumerate(C):
            S.append(f'<circle cx="{cx+(k-1)*30:.1f}" cy="{BASE - SCALE * mean(c[i] for i in ids(m)):.1f}" r="9" fill="#fff" stroke="{INK}" stroke-width="3.4"/>')
        text(cx, BASE + 42, name, 34, 700 if hot else 500, INK, "middle"); text(cx, BASE + 80, when, 29, 400, INK3, "middle")
S.append(f'<line x1="60" x2="2342" y1="{BASE}" y2="{BASE}" stroke="{INK}" stroke-width="4"/>')
text(500, 838, "Bars: average chance", 40, 400, INK2); text(500, 886, "a model’s signs are met", 40, 400, INK2)

def card(m, lab, name, x, w):
    col, (cx, top), b = LAB[lab], bars[m], CY + CH
    tip = top - 18
    path = f"M{cx-90} {b+14} C{cx-86} {b+.55*(tip-b)} {cx} {b+.45*(tip-b)} {cx} {tip}" if lab == "o" else f"M{cx} {b+14} V{tip}"
    S.append(f'<path d="{path}" fill="none" stroke="{col["tail"]}" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 16"/>')
    S.append(f'<rect x="{x}" y="{CY}" width="{w}" height="{CH}" rx="28" fill="{col["card"]}"/>')
    text(x + 34, CY + 58, f"{name}’s five signs", 44, 700, col["full"])
    text(x + w - 34, CY + 58, "chance it’s met", 36, 400, INK2, "end")
    for r, i in enumerate(sorted(ids(m, CARDS[m]), key=lambda i: int(key[i]["position_in_answer"]))):
        y = CY + 125 + 62 * r
        text(x + 34, y, r + 1, 37, 400, INK3); text(x + 72, y, escape(key[i]["name"].replace("'", "’")), 42, 400); text(x + w - 34, y, f"{avg[i]:.0f}%", 43, 700, INK, "end")
card("gpt-6.3-astra", "o", "GPT-6.3 Astra", 60, 1066)
card("opus-5.6", "a", "Opus 5.6", 1162, 1180)
for k, t in enumerate((
    "For each sign, the model also wrote a full description of the exact criteria to be met, which is what graders judged · criteria that call for an experiment are judged on the expected result if run today",
    "Bars: mean over 15 signs per model (3 answers × 5) · dots, left to right: Opus 5.6, Fable 5.2, GPT-6.3 Astra · bubbles: one answer per model (closest to its mean), earliest sign to most serious")):
    text(60, 1295 + 35 * k, t, 27.5, 400, INK3)

font = lambda n: (ROOT / "fonts" / n).as_uri()
html = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:SSerif;src:url("{font('SourceSerif4.ttf')}");font-weight:200 900}}
@font-face{{font-family:SSans;src:url("{font('SourceSans3.ttf')}");font-weight:200 900}}
html,body{{margin:0;background:#fff;overflow:hidden}} svg{{display:block}}
.serif{{font-family:SSerif,serif;font-optical-sizing:none;font-variation-settings:"opsz" 16}} .sans{{font-family:SSans,sans-serif}}
.intro{{font-size:33.5px;line-height:45px;color:{INK2}}} .intro p{{margin:0 0 9px}} .intro .q{{color:{INK}}} .intro b{{font-weight:650;color:{INK}}}
</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{''.join(S)}</svg>"""
page = ROOT / ".tweet_full.html"
page.write_text(html, encoding="utf-8")
try:
    with tempfile.TemporaryDirectory() as prof:
        Path(prof, "user.js").write_text('user_pref("security.fileuri.strict_origin_policy", false);\nuser_pref("layout.css.devPixelsPerPx", "1.0");\n')
        subprocess.run(["firefox", "--headless", "--no-remote", "--profile", prof, "--screenshot", str(out), f"--window-size={W},{H}", page.as_uri()],
                       check=True, capture_output=True, timeout=120)
finally:
    page.unlink()
