# Release checklist

Only maintainers with explicit approval to publish should perform the remote steps. Run from the repository root. The examples use PowerShell and GitHub CLI. Do not reuse or move a published tag.

## Prepare a candidate

1. Confirm the target repository, version and scope. Review [Unreleased](../CHANGELOG.md), both READMEs, Skill instructions and the actual diff since the last release. Move relevant entries into the dated version section before finalizing the candidate.
2. Run the [local checks](../CONTRIBUTING.md). Confirm the working tree is clean, the intended commit is on remote main and the [test matrix](https://github.com/drunkingcloud/perplexity-context-meter/actions/workflows/tests.yml) is green for that SHA. Check for an existing tag or draft release. Stop on any mismatch.
3. Build only from tracked files. In PowerShell, run each command separately and stop on the first failure:

```powershell
$sha = git rev-parse HEAD
$stage = Join-Path $env:TEMP ("pcm-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $stage
git archive -o "$stage/export.zip" $sha context-meter LICENSE
Expand-Archive "$stage/export.zip" "$stage/pack"
Move-Item "$stage/pack/LICENSE" "$stage/pack/context-meter/LICENSE"
python -m zipfile -c "$stage/context-meter.zip" "$stage/pack/context-meter"
python -m zipfile -t "$stage/context-meter.zip"
python -m zipfile -l "$stage/context-meter.zip"
Get-FileHash "$stage/context-meter.zip" -Algorithm SHA256
```

4. Inspect the archive. For the current layout expect only `context-meter/SKILL.md`, `context-meter/scripts/meter.py` and `context-meter/LICENSE` plus directories. Verify any intentional additions. Test the extracted script with `--help`. Record the hash of this exact ZIP; rebuilding may change timestamps.

## Publish and verify

1. Create an annotated version tag on the verified SHA and push only that tag. Wait for its Actions run. If a check fails, investigate before publishing; do not force-update a public tag.
2. Create a GitHub Release from the existing tag with `gh release create` and `--verify-tag`. Attach the verified `context-meter.zip`. Include English and Chinese notes, prerequisites, known limits, the SHA-256 value and links pinned to the new tag. GitHub source archives are not Skill installers.
3. Check the release URL, tag target and draft/prerelease flags. For a stable release, check Latest. Download the asset to a fresh directory and compare SHA-256 with the original. Example for an existing release:

```powershell
$tag = Read-Host "Published tag"
$dest = Join-Path $env:TEMP ("pcm-check-" + [guid]::NewGuid())
gh release download $tag -p context-meter.zip -D $dest
Get-FileHash "$dest/context-meter.zip" -Algorithm SHA256
```

4. Report the verified URLs, digest and remaining gaps. Refresh [handoff state](HANDOFF.md) for the next cycle. Publishing a ZIP does not update anyone's installed Skill.
