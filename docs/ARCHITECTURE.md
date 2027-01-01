# Architecture and measurement contract

The optional [Skill](../context-meter/SKILL.md) runs the same [Python entry point](../context-meter/scripts/meter.py) as a terminal user. There is no separate service or database. The Skill interprets the result; the script does not choose a handoff policy.

## Data path

1. `session_id` accepts a canonical HTTPS Computer task URL with a lowercase UUID. Bare IDs, query strings, fragments and `last` are not accepted.
2. `collect` invokes the [official CLI](https://github.com/perplexityai/perplexity/blob/main/docs/reference/cli-commands.md) for `show`, `usage` and JSONL `export` with the same explicit ID. Each process has a 90-second timeout. CLI requests may use the network.
3. `show.web_url` must match the requested public ID. The internal `show.id` can differ. `verify` accepts either identifier in usage and the single export task; an explicit foreign row ID in `task_id` aborts the report. An absent row-level task ID is not itself a mismatch.
4. After collection, `offline_encoder` installs a process-wide Python audit hook rejecting socket events and new subprocesses. Use a fresh process for each invocation. This is not an OS sandbox. Cache the vocabulary beforehand.
5. `summarize` works in memory. The first occurrence of a nonempty item ID wins. Items without IDs are not deduplicated. The entire export is buffered, so memory grows with history.

## What gets counted

| Export kind | JSON category | Value |
| --- | --- | --- |
| user_message | user | markdown, falling back to text |
| answer_markdown | answer | markdown, falling back to text |
| note | note | markdown, falling back to text |
| step | detail | detail only; absent, null or empty string adds no tokens |

Non-string values use compact JSON with unescaped Unicode. Each item is encoded separately with `o200k_base.encode_ordinary`. Source cards, titles, attachments outside these fields and hidden model inputs are not added. Counting each item separately is not equivalent to tokenizing a concatenated transcript.

## JSON consumer notes

- `total` is the sum of the four categories. `categories.*` reports item count, tokens and percentage share. Rounding can prevent shares from summing to exactly 100.
- `percent` is 100 × total / soft_budget, not capped. The default is 80,000. The terminal bar saturates at 100%; the number does not.
- `recent` contains up to five turns in numeric order with added and cumulative totals, step count and answered flag. `mean_last5_answered` uses the latest five turns with a nonempty answer, even if outside that window; null means none. Unanswered does not imply running.
- `tools` lists up to 12 tool names. `other_steps` counts remaining steps. `missing_details` counts steps without usable detail. Treat tool names and coverage metadata as potentially identifying.
- `model`, `effort`, `status`, `credits` and `coverage` come from CLI metadata. They may be absent or provisional. Never infer billing or prompt caching from the token totals.

Consume stdout only after a zero exit status. On failure, check the CLI version, access and cache locally; do not attach raw CLI output to a public report.
