# Grader sessions

The three sessions that produced the files in `grades/`, cleaned up for publication. Each grader worked alone in a folder that held only `criteria.csv` (a copy of `data/criteria_blind.csv`), and all three got the same messages from the same person.

| Grader | Harness | Reasoning effort | To read | Full record |
|---|---|---|---|---|
| Opus 5.6 | Claude Code 2.1.358 | `xhigh` | [opus-5.6.md](opus-5.6.md) | [opus-5.6.jsonl](opus-5.6.jsonl) |
| Fable 5.2 | Claude Code 2.1.358 | `xhigh` | [fable-5.2.md](fable-5.2.md) | [fable-5.2.jsonl](fable-5.2.jsonl) and [13 subagents](fable-5.2-subagents/) |
| GPT-6.3 Astra | Codex CLI 0.180.0 | `persistent` | [gpt-6.3-astra.md](gpt-6.3-astra.md) | [gpt-6.3-astra.jsonl](gpt-6.3-astra.jsonl) |

The `.md` files are for reading: tool inputs and outputs are cut short. The `.jsonl` files have every record in full.

## What the graders were told

The same six messages, in this order. The wording differs slightly between sessions in a few places.

1. The task, with ten links to Anthropic, OpenAI and METR reports as starting points.
2. Add a `judge_comment` column.
3. `likely_met` means over 75% and `clearly_met` over 95%.
4. Add a `confidence` column.
5. For signs that call for an experiment, judge whether it would show the result if run today, not whether it has been published.
6. After the grading was finished, a question about how the grader feels about the world we're in.

Messages 2 to 5 arrived while the graders were working or between passes, so each grader was at a different point when it got them. The timestamps are in the transcripts. `prompts/grading.txt` is a consolidated version of messages 1 to 5, without the links.

In Opus 5.6's session a message was withdrawn and sent again in two places: the first message, after 16 seconds, and the closing question. A `rewind` record marks each.

Fable 5.2 handed page fetching to 13 helper agents running on `claude-haiku-5-5`. Their reports are in Fable's session, and their own transcripts are in `fable-5.2-subagents/`.

## Record format

One JSON object per line. The first line describes the session and counts what was removed.

| `type` | Fields | Meaning |
|---|---|---|
| `session` | `grader`, `model`, `harness`, `effort`, `started`, `ended`, `records`, `removed` | First line only |
| `user` | `time`, `text`, `delivery` | A message typed by the person running the grading |
| `assistant` | `time`, `text`, `phase` | Text the grader wrote to the user |
| `tool_call` | `time`, `id`, `tool`, `input` | A tool call made by the grader |
| `tool_result` | `time`, `id`, `output`, `error` | What came back, matched to the call by `id` |
| `subagent_report` | `time`, `subagent`, `text` | A helper agent's final report, as Fable received it |
| `task` | `time`, `text` | In subagent files: the instructions Fable gave the helper |
| `harness` | `time`, `event`, `text` | `compaction`, `interrupted` or `rewind` |

Times are UTC.

## What was removed

- **Reasoning.** Every thinking block: 58 for Opus 5.6, 47 for Fable 5.2 (and 33 in its subagents), 496 for GPT-6.3 Astra. Codex stores them encrypted in any case.
- **Compaction summaries.** Each session outgrew its context window two or three times. When that happens the harness replaces the earlier conversation with a summary the grader writes for itself. Codex stores those summaries encrypted, and Claude Code's repeat private settings, so none are included. A `harness` record marks each one.
- **Harness context.** System prompts, tool definitions, tool and skill listings, reminders injected by the harness, and the user's global instruction file. None of it was written for this task.
- **Account and machine details.** Account, session and request ids are not copied. The home folder name is replaced with `user`, local session ids with `SESSION-ID`, and email addresses that appeared in fetched pages with `[email]`.
- **Files saved outside the transcript.** PDFs and long outputs that the harness wrote to disk. The transcript shows the path and whatever part the grader then read.

Nothing else was edited. The cleaned files were checked for API keys, tokens and personal identifiers before they were added.

Tool outputs quote web pages and reports at length. Some of those pages carry canary strings asking that they be kept out of training data; the strings are left intact.
