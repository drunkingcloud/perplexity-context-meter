# Security and privacy

Use the [latest release](https://github.com/drunkingcloud/perplexity-context-meter/releases/latest) when reproducing a problem. No separate maintenance branches are promised.

## Report a sensitive problem

Do not publish a private task link, exported transcript, credentials, raw tool detail, screenshots of account data or a working exploit in an issue. If GitHub offers **Report a vulnerability** on the Security tab, use that private channel. If it does not, open a minimal issue asking the maintainer to arrange a private channel. Do not include sensitive details in that request.

For a private report, include the affected version, OS, Python and CLI versions, expected vs. actual behavior and a sanitized reproduction using invented data. If credentials were exposed, revoke them with the issuing service before sharing any report.

## Data boundaries

- The CLI uses its existing sign-in and can contact Perplexity. Only run it on a device and session you are authorized to access.
- The meter processes the exported transcript in memory. It does not save a transcript file. Shell history may still retain the URL, and aggregate output can reveal tool names or account metadata.
- The offline phase is a Python-level safeguard, not a sandbox. Install dependencies from trusted sources. Verify release assets using the [release checklist](docs/RELEASING.md).
