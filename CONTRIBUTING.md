# Contributing

For installation see [English](README.md) or [简体中文](README.zh-CN.md). For a new agent session use the [copyable handoff](docs/HANDOFF-PROMPT.md).

## Develop locally

1. Start from an up-to-date fork or checkout. Keep unrelated edits on their existing branch. Describe the problem and expected behavior before proposing a new feature.
2. Use Python 3.10+ from the repository root. The synthetic suite and help screen need only the standard library:

   ```shell
   python -B -m unittest discover -s tests -v
   python -B context-meter/scripts/meter.py --help
   ```

3. For tokenizer changes, follow the README setup in an isolated environment. Prefer synthetic inputs. Do not request credentials, private links or session exports from contributors. Check [security and privacy](SECURITY.md) before filing a report.
4. Add a regression test that fails before a bug fix and passes after it. Keep the [output contract](docs/ARCHITECTURE.md) and both READMEs aligned. Note user-visible changes under Unreleased in [CHANGELOG.md](CHANGELOG.md).
5. Check `git diff --check`, `git diff --cached --check` and `git status --short`. Review the exact staged diff. Do not include generated ZIPs or real transcripts.

## Submit a pull request

Explain what changed, why, how to reproduce with synthetic data, which tests ran and any unverified platforms. For counting changes, show a small before/after example and explain the effect on JSON consumers. For changes to the Skill bundle, check the [packaging steps](docs/RELEASING.md).

The [workflow](.github/workflows/tests.yml) checks dependency installation, tokenizer discovery, CLI help, synthetic tests and ZIP integrity on Ubuntu and Windows. A green workflow is not proof of live account compatibility.
