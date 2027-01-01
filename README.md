# Perplexity Context Meter

[![Tests](https://github.com/drunkingcloud/perplexity-context-meter/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/drunkingcloud/perplexity-context-meter/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/drunkingcloud/perplexity-context-meter)](https://github.com/drunkingcloud/perplexity-context-meter/releases/latest)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

English | [简体中文](README.zh-CN.md)

Count tokens in an exported Perplexity Computer conversation without installing a plugin. Run one Python command to see how much text came from your prompts, answers, progress notes and tool steps. An optional personal Skill can help you decide whether to start a fresh session.

**This measures exported history, not the model’s live context window.** The 80,000-token default is a configurable reminder, not a Perplexity limit. This is an independent, unofficial project.

## Quick start

Use Python 3.10+ and a signed-in [Perplexity CLI](https://github.com/perplexityai/perplexity) with access to the session. Tested on Windows with PowerShell. Install the dependencies and cache the [tiktoken](https://github.com/openai/tiktoken) vocabulary once:

```powershell
git clone https://github.com/drunkingcloud/perplexity-context-meter.git
cd perplexity-context-meter
python -m pip install -r requirements.txt
python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"
```

In PowerShell, paste your canonical Computer task link at the prompt. Use the form `https://www.perplexity.ai/computer/tasks/<uuid>` without a query string or fragment.

```powershell
$url = Read-Host "Computer task URL"
```

Run the first command for a readable report, or the second for JSON with a custom budget:

```powershell
python -B context-meter/scripts/meter.py "$url"
python -B context-meter/scripts/meter.py "$url" --budget 60000 --json
```

## Reading a report

Illustrative excerpt with synthetic data:

```text
Exported history [######..............] 24,000 / 80,000 (30.0% of soft budget, not live context)
user           1,200 tokens    5.0%  (6 items)
answer        10,800 tokens   45.0%  (6 items)
note             240 tokens    1.0%  (2 items)
detail        11,760 tokens   49.0%  (18 items)
```

Here, tool details account for nearly half the exported tokens. If you are troubleshooting, filter long logs locally before sending more output. The percentage can exceed 100% without implying that the model has run out of context.

- **Counting:** The script deduplicates item IDs and tokenizes each field separately with `o200k_base`. Structured tool details are serialized as compact JSON. Missing details count as steps but add no tokens.
- **Trends:** The report shows the last five turns and averages the last five turns with a nonempty formal answer. An unanswered turn may be incomplete. The tool breakdown lists the top 12 names and groups the remainder.
- **Limits:** Source cards, hidden instructions and unexported data are excluded. The report cannot reconstruct automatic compaction, cache hits or billed tokens. Credits are reported separately as returned by the CLI.

## Optional personal Skill

Download `context-meter.zip` from the [latest release](https://github.com/drunkingcloud/perplexity-context-meter/releases/latest), or package the [Skill](context-meter/SKILL.md) and its bundled script from the repository root:

```powershell
python -m zipfile -c context-meter.zip context-meter
```

Import the ZIP into [My Skills](https://www.perplexity.ai/computer/skills). In a device session with the same prerequisites, ask **“Run a context audit”** or type `/ctx` for a short report. This is a prompt, not a built-in slash command. The Skill interprets the report; the standalone script only measures. Repackage and update the installed copy after changing the code.

## Privacy and troubleshooting

The [CLI session commands](https://github.com/perplexityai/perplexity/blob/main/docs/reference/cli-commands.md) (`show`, `usage`, `export`) may use the network. The script checks the requested URL and session identifiers, processes the transcript in memory and blocks network access during tokenization. It prints aggregates, not raw messages. Keep private URLs and exports out of issue reports.

- **CLI not found:** On Windows the script checks `%LOCALAPPDATA%\perplexity\cli\current\perplexity.exe` before PATH. Elsewhere put `perplexity` on PATH.
- **Vocabulary unavailable:** Repeat the cache command with the same Python interpreter and user account.
- **Identity mismatch:** Copy the canonical task link again. The script stops rather than guessing the most recent session.

## Tests

Run the synthetic tests without a live account: `python -B -m unittest discover -s tests -v`.

## Development and handoff

Starting a new agent session? Copy the [handoff prompt](docs/HANDOFF-PROMPT.md). It works without a prior chat and defaults to read-only checks when no task is supplied.

| I want to… | Start here |
| --- | --- |
| Resume work | [Agent rules](AGENTS.md) · [Handoff state](docs/HANDOFF.md) |
| Understand counts and JSON | [Architecture](docs/ARCHITECTURE.md) |
| Propose a change | [Contributing](CONTRIBUTING.md) · [Roadmap](docs/ROADMAP.md) |
| Report sensitive issues | [Security and privacy](SECURITY.md) |
| Review or publish a version | [Changelog](CHANGELOG.md) · [Release checklist](docs/RELEASING.md) |

## License

[MIT](LICENSE) © 2027 drunkingcloud.
