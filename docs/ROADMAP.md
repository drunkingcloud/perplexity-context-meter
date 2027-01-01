# Roadmap / 候选方向

These are proposals, not scheduled releases or permission to implement. No version or deadline is assigned.

| Priority | Candidate | Acceptance criteria |
| --- | --- | --- |
| First | Synthetic CLI boundary tests / 模拟 CLI 集成测试 | Mock subprocess responses for show, usage and export. Cover different public/internal IDs, UTF-8 text, mismatched sessions, malformed JSONL and timeout. Ensure no real CLI, network or private text in output. |
| Next | Setup diagnostics / 环境自检 | Report CLI discovery, Python and local vocabulary readiness without querying a session or downloading files. Missing prerequisites give an actionable error. |
| Explore | Portable installation / 简化安装 | Compare single-command install options with the existing Python workflow. Keep the CLI independent of Skill installation and verify a clean Windows environment. |

Before persistence or desktop monitoring, agree on consent, data retention and deletion. Before adding live window or cache metrics, require a documented, testable data source. Do not use an estimate as a substitute for unavailable telemetry.
