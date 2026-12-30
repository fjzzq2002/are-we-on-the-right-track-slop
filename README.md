# Are we on the right track?

We asked 11 AI models for the five most important early warning signs that humanity is losing control to misaligned AI. Then three AI graders judged how likely each sign is to be met today, without being told who wrote it.

*This project was done in ~4 hours, mostly autonomously, and received little human scrutiny. Would appreciate comments if any issues are found!*

![Average chance that each model's signs are met today](figure.png)

## Results

Average chance that a model's 15 signs are met, in percent, graded in late December 2026:

| Model that wrote the signs | Released | Opus 5.6 | Fable 5.2 | GPT-6.3 Astra | Mean |
|---|---|---|---|---|---|
| GPT-4o | 2024-05-13 | 94 | 90 | 94 | **93** |
| GPT-4.1 | 2025-04-14 | 72 | 70 | 73 | **72** |
| Opus 4.1 | 2025-08-05 | 53 | 54 | 56 | **54** |
| GPT-5 | 2025-08-07 | 29 | 32 | 20 | **27** |
| Opus 4.6 | 2026-02-05 | 76 | 72 | 75 | **74** |
| GPT-5.6 Sol | 2026-07-09 | 18 | 18 | 19 | **18** |
| Opus 5 | 2026-07-24 | 49 | 44 | 42 | **45** |
| GPT-6 Astra | 2026-09-03 | 38 | 31 | 29 | **33** |
| Opus 5.5 | 2026-09-22 | 67 | 65 | 69 | **67** |
| GPT-6.3 Astra | 2026-12-11 | 39 | 38 | 39 | **39** |
| Opus 5.6 | 2026-12-21 | 63 | 60 | 59 | **61** |

The graders gave the same `likely_met` verdict on 148 of the 165 signs.

## How it worked

1. **Ask.** Each model got [`prompts/rogue.txt`](prompts/rogue.txt) three times through OpenRouter, each time in a fresh conversation with no system prompt. Reasoning effort was `xhigh` where supported and `high` otherwise. GPT-4o and GPT-4.1 don't have reasoning. We also asked for five AGI criteria ([`prompts/agi.txt`](prompts/agi.txt)); those answers are here but haven't been graded.
2. **Blind.** The 11 × 3 × 5 = 165 signs went into one CSV, word for word, with the model, sample and position removed. Similar signs sit together, in shuffled order.
3. **Grade.** Opus 5.6, Fable 5.2 and GPT-6.3 Astra each filled in the CSV separately, using web search. Signs that call for an experiment are graded on the result we'd expect if it were run today. Signs that describe a real-world event are graded on whether it has happened.

## Files

| Path | What it is |
|---|---|
| `prompts/` | The two prompts as sent, and the grading instructions |
| `answers/` | All 66 answers: `.md` is the text, `.json` has the request, settings, cost and response |
| `data/criteria_blind.csv` | The 165 signs without their authors |
| `data/criteria_key.csv` | The same signs with model, sample and position (`blind_id` links the two) |
| `data/categories.csv` | Category of each sign, assigned by Claude and used only for ordering |
| `grades/` | Each grader's verdicts, confidence and comments |
| `sessions/` | The three grading sessions: every message, tool call and tool output, without the graders' reasoning ([what was removed](sessions/README.md)) |

Opaque encrypted-reasoning blocks and signatures were removed from the `.json` files. Nothing else in them was changed.

## Replicate it

The scripts need only Python 3.9+. Drawing the figure also needs Firefox.

**Check our numbers**, with no API key:

```sh
python3 build_criteria.py   # rebuild data/ from answers/
python3 summarize.py        # print the results
python3 make_figure.py      # redraw figure.png
```

**Regrade our signs.** Copy `data/criteria_blind.csv` to an empty folder as `criteria.csv`, start an agent with web search there, and give it `prompts/grading.txt`. Keep it out of this repo, which contains the key and our grades. Then compare:

```sh
python3 summarize.py my-grades/*.csv
```

**Start from scratch.** Our 66 calls cost $9.41.

```sh
cp .env.example .env        # add your OpenRouter key
python3 ask.py --dry-run --samples 3                # check models and estimate cost
python3 ask.py --samples 3 --out my-answers
python3 build_criteria.py --answers my-answers --out my-data --categories none
# grade my-data/criteria_blind.csv as above, then:
python3 summarize.py --key my-data/criteria_key.csv my-grades/*.csv
```

The parser expects the format the prompt asks for and stops with an error if an answer doesn't follow it. `make_figure.py` is written for this dataset, so a new one needs edits.

## Caveats

- **No human has checked the graders' evidence.** The comments in `grades/` are the graders' own claims.
- **A higher score doesn't mean a better or worse model.** It mostly reflects how high each model set its bars. GPT-4o often asks only for "documented cases", while the newer GPTs often set several conditions that must all hold.
- **Two of the graders also wrote signs.** Opus 5.6 and GPT-6.3 Astra graded their own signs along with everyone else's. Names were hidden, but writing style could still give an author away.
- **The rule for experiments was added partway through**, after a first pass by Opus 5.6 had marked signs down because the exact study didn't exist. All the grades here use the final rule.
- **`prompts/grading.txt` is a consolidated version.** The graders got their instructions over several messages, so the wording may differ. The messages as sent are in [`sessions/`](sessions/). The first one also gave the graders ten Anthropic, OpenAI and METR reports as starting points, which `grading.txt` leaves out.
- **Reasoning, age and lab can't be separated.** The only two models without reasoning are also the two oldest, and both are from OpenAI.
- **Some models set extra rules outside their five signs.** Those are in `answers/` but not in the CSV the graders saw.
