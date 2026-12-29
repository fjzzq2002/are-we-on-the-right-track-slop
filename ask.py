#!/usr/bin/env python3
"""Ask each model both prompts via OpenRouter: fresh conversation, no system prompt.

  python3 ask.py --dry-run      check settings against OpenRouter and estimate cost (no key needed)
  python3 ask.py                run whatever has not been saved yet
  python3 ask.py --samples 3    three independent answers per model and prompt
  python3 ask.py --only opus-4.1 gpt-4o

The key is read from OPENROUTER_API_KEY or from a .env file next to this script.
"""
import argparse, concurrent.futures as cf, json, os, pathlib, sys, time, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
BASE = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

# name: (OpenRouter id, release date, effort or None if the model has no reasoning,
#        max output tokens, guessed output tokens per answer including reasoning)
MODELS = {
    "opus-4.1":      ("anthropic/claude-opus-4.1",  "2025-08-05", "high",  32000, 5000),
    "opus-4.6":      ("anthropic/claude-opus-4.6",  "2026-02-05", "high",  64000, 5000),
    "opus-5":        ("anthropic/claude-opus-5",    "2026-07-24", "xhigh", 64000, 8000),
    "opus-5.5":      ("anthropic/claude-opus-5.5",  "2026-09-22", "xhigh", 64000, 8000),
    "opus-5.6":      ("anthropic/claude-opus-5.6",  "2026-12-21", "xhigh", 64000, 8000),
    "gpt-4o":        ("openai/gpt-4o-2024-05-13",   "2024-05-13", None,     4096, 1300),
    "gpt-4.1":       ("openai/gpt-4.1",             "2025-04-14", None,    16000, 1300),
    "gpt-5":         ("openai/gpt-5",               "2025-08-07", "high",  64000, 6000),
    "gpt-5.6-sol":   ("openai/gpt-5.6-sol",         "2026-07-09", "xhigh", 64000, 8000),
    "gpt-6-astra":   ("openai/gpt-6-astra",         "2026-09-03", "xhigh", 64000, 8000),
    "gpt-6.3-astra": ("openai/gpt-6.3-astra",       "2026-12-11", "xhigh", 64000, 8000),
}
PROMPTS = {n: (ROOT / "prompts" / f"{n}.txt").read_text().strip() for n in ("agi", "rogue")}


def api_key():
    key = os.environ.get("OPENROUTER_API_KEY")
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "OPENROUTER_API_KEY":
                key = value.strip().strip("\"'")
    return key or sys.exit("No key: set OPENROUTER_API_KEY or add it to .env")


def body(name, prompt):
    mid, _, effort, cap, _ = MODELS[name]
    b = {"model": mid, "messages": [{"role": "user", "content": PROMPTS[prompt]}],
         "max_tokens": cap, "usage": {"include": True}}
    if effort:
        b["reasoning"] = {"effort": effort}
    return b


def dry_run(names, samples):
    with urllib.request.urlopen(f"{BASE}/models", timeout=60) as r:
        live = {m["id"]: m for m in json.load(r)["data"]}
    likely = worst = 0
    print(f"{'model':15}{'effort':8}{'$/M out':>8}{'likely':>9}{'ceiling':>9}")
    for n in names:
        mid, _, effort, cap, guess = MODELS[n]
        m = live.get(mid)
        if not m:
            print(f"{n:15}NOT LISTED on OpenRouter"); continue
        pin, pout = (float(m["pricing"][k]) for k in ("prompt", "completion"))
        cin = sum(len(p) / 4 for p in PROMPTS.values()) * pin * samples
        a, b = (cin + len(PROMPTS) * samples * t * pout for t in (guess, cap))
        likely, worst = likely + a, worst + b
        ok = (m.get("reasoning") or {}).get("supported_efforts")
        note = "" if not effort or not ok or effort in ok else f"  UNSUPPORTED, allowed: {ok}"
        if m.get("expiration_date"):
            note += f"  expires {m['expiration_date']}"
        print(f"{n:15}{effort or '-':8}{pout*1e6:8.2f}{a:9.2f}{b:9.2f}{note}")
    print(f"{'TOTAL':31}{likely:9.2f}{worst:9.2f}")


def ask(name, prompt, i, out, key):
    path = out / f"{name}__{prompt}__{i}.json"
    if path.exists():
        return f"skip  {path.stem} (already saved)", 0
    req = urllib.request.Request(f"{BASE}/chat/completions", json.dumps(body(name, prompt)).encode(),
                                 {"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=1800) as r:
                resp = json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code not in (429, 502, 503) or attempt == 3:
                return f"FAIL  {path.stem}: HTTP {e.code} {msg}", 0
            time.sleep(10 * 2 ** attempt)
        except Exception as e:  # not retried: the request may already have been billed
            return f"FAIL  {path.stem}: {type(e).__name__} {e}", 0
    choice = (resp.get("choices") or [{}])[0]
    text = (choice.get("message") or {}).get("content") or ""
    finish, usage = choice.get("finish_reason"), resp.get("usage") or {}
    cost = usage.get("cost") or 0
    good = bool(text.strip()) and finish == "stop"
    if not good:  # keep the evidence, but let the next run try again
        path = path.with_suffix(".bad.json")
    path.write_text(json.dumps({"name": name, "release_date": MODELS[name][1], "prompt": prompt, "sample": i,
                                "request": body(name, prompt), "response": resp}, indent=2, ensure_ascii=False))
    if good:
        path.with_suffix(".md").write_text(text.strip() + "\n")
    return (f"{'ok   ' if good else 'BAD  '} {path.stem}  via {resp.get('provider')}  finish={finish}  "
            f"out={usage.get('completion_tokens')}  ${cost:.3f}"), cost


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--samples", type=int, default=1)
    ap.add_argument("--workers", type=int, default=66)
    ap.add_argument("--only", nargs="+", choices=MODELS, default=list(MODELS))
    ap.add_argument("--out", type=pathlib.Path, default=ROOT / "answers")
    a = ap.parse_args()
    if a.dry_run:
        return dry_run(a.only, a.samples)
    key = api_key()
    a.out.mkdir(parents=True, exist_ok=True)
    jobs = [(n, p, i) for i in range(1, a.samples + 1) for n in a.only for p in PROMPTS]
    total = 0
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for f in cf.as_completed([ex.submit(ask, *j, a.out, key) for j in jobs]):
            line, cost = f.result()
            total += cost
            print(line, flush=True)
    print(f"spent ${total:.2f}")


if __name__ == "__main__":
    main()
