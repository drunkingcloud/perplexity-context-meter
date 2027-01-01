# Perplexity Context Meter

Start a takeover with [the handoff](docs/HANDOFF.md). Check `git status -sb`, `git remote -v` and `git log -1 --oneline` before edits. Preserve unrelated work, including ignored local packages. Never reset, clean, switch branches or overwrite an existing checkout to make it match these notes.

- **New features:** inspect existing solutions, propose a short design and acceptance tests, then wait for maintainer approval before coding. A roadmap entry is not approval. For an approved change, implement only that scope.
- **Counting or CLI changes:** consult [architecture and output contract](docs/ARCHITECTURE.md). Keep one explicit session, verified identity, local tokenization and aggregate-only output. Historical counts are not live context, cache or billing telemetry.
- **Testing:** use synthetic inputs. Run `python -B -m unittest discover -s tests -v` and `python -B context-meter/scripts/meter.py --help` from the root. Never use a real session for routine tests.
- **Before delivery:** check `git diff --check` plus staged changes and untracked files. Update both READMEs for user-facing changes, [CHANGELOG](CHANGELOG.md) for release notes, and the handoff when the next action changes. Report changed files, actual verification, unverified work and next action.
- **Publishing:** only push, tag, publish a release or update a personal Skill when explicitly requested. Follow [release checks](docs/RELEASING.md). Do not infer authorization from a previous release.
