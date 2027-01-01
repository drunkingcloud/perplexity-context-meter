# Maintainer handoff

**Last reviewed baseline:** [v0.1.0](https://github.com/drunkingcloud/perplexity-context-meter/releases/tag/v0.1.0), commit `0863c5d`. This is a release anchor, not a claim about today's HEAD. The documentation added after it does not change the runtime. Verify local changes, remote main and latest release independently.

## What exists

| Need | Start here |
| --- | --- |
| Standalone command or JSON | [meter.py](../context-meter/scripts/meter.py): `collect`, `verify`, `offline_encoder`, `summarize`, `display` |
| Agent invocation and A/B/C advice | [SKILL.md](../context-meter/SKILL.md). The installed personal copy is separate from Git. |
| Test coverage | [test_meter.py](../tests/test_meter.py) and [CI matrix](../.github/workflows/tests.yml) |
| Metrics or schema changes | [Counting contract](ARCHITECTURE.md) |
| Packaging and publication | [Release checklist](RELEASING.md) |

## Evidence and limits

- The first release passed [six CI jobs](https://github.com/drunkingcloud/perplexity-context-meter/actions/runs/53170401541). Five synthetic tests cover URL validation, ID aliases, duplicates/missing detail, rolling statistics and empty input. The fake encoder counts characters to test aggregation, not real tokenization.
- A Windows device run used the official CLI and cached vocabulary. The installed Skill and standalone script agreed for the same snapshot. CI does **not** verify a signed-in account, a live model or automatic Skill triggering. Do not repeat a live export without permission.
- No desktop hooks, background service, persistent history, forced compaction or cache telemetry. No task is implicitly approved for the next version.

## Next decision

If no new request is attached, propose the [synthetic CLI boundary test](ROADMAP.md) first. It exercises the gap between the current unit tests and real CLI behavior without touching a user session. If a task is supplied, it takes priority.

When handing off unfinished work, replace this section with the verified branch/commit, modified paths, exact failing check or last passing check, unresolved decision and first safe next action. Omit local identities, private URLs, transcripts and credentials.
