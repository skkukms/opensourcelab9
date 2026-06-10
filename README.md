# Lab10 — Announcement → JSON Extraction with Prompting

Read a short **field-trip announcement** and extract the key information as a
**JSON object**, by prompting a small LLM (**`Qwen/Qwen3-1.7B`**).

The 5 fields to extract:

| key | meaning | when missing |
|-----|---------|--------------|
| `when` | departure date/time | `null` |
| `where` | destination / place | `null` |
| `items` | list of things to bring (array) | `null` |
| `task` | activity / mission on site | `null` |
| `teacher` | name of the teacher in charge | `null` |

An announcement **may or may not** contain each piece of information. Part of the
task is to leave missing information as `null` instead of inventing it.

## Run

```bash
# full evaluation on all 100
uv run main.py

# a single strategy
uv run main.py --method naive
uv run main.py --method improved
```

## Results (TODO)

| metric | naive | improved |
|---|---|---|
| JSON parse rate |  |  |
| overall field accuracy |  |  |
| items F1 |  |  |

Per-field accuracy:

| field | naive | improved |
|---|---|---|
| when |  |  |
| where |  |  |
| items |  |  |
| task |  |  |
| teacher |  |  |

## Prompting Strategy (TODO)

...
