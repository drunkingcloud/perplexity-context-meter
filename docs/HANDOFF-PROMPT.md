# Perplexity Context Meter｜新会话接手提示词

复制下方整段给有终端权限的 Agent。可在末尾追加本次需求；不追加时，默认完成接手核验并提出下一步，不改代码。

```text
请接手 Perplexity Context Meter，使用简体中文汇报。无需旧对话。
仓库：https://github.com/drunkingcloud/perplexity-context-meter

1. 优先使用已打开的项目目录，核对 git rev-parse --show-toplevel、git remote -v、git status -sb、git log -1 --oneline。不要输出含凭据的远端地址。没有本地副本时，在可写工作区用 git clone https://github.com/drunkingcloud/perplexity-context-meter.git 克隆到新目录。已有同名目录但身份不符时停止，不覆盖。
2. 先读 AGENTS.md 和 docs/HANDOFF.md。能联网时用 git ls-remote origin refs/heads/main 核对远端；用 gh release view --json tagName,url 或发布页确认最新版本。离线时标注未核验。分支差异、未提交修改先辨明，不自动 pull、reset、clean、stash 或切换分支。
3. 从仓库根目录执行 python -B -m unittest discover -s tests -v 和 python -B context-meter/scripts/meter.py --help。缺少 python 时尝试 python3。记录失败，区分环境问题和代码问题。只用合成数据，不导出真实对话，不读取凭据。
4. 以本次用户明确交付的任务为准。已批准的方案直接按范围执行、测试、更新文档。新功能先查可复用方案，写简短设计和验收条件，等确认再编码。没有具体任务时，读取 docs/ROADMAP.md，给出一项最值得做的建议和验收标准后停止，不把路线图当授权。
5. 保持独立 CLI 可用、Skill 可选。只处理明确指定的会话；历史 Token 不等于真实上下文或缓存命中。未经本次明确授权，不推送、不发布、不更新个人 Skill。
6. 最后简报：分支和提交、已完成、已验证、未验证或阻塞、建议下一步。不要复述全部文档。
```

已在仓库根目录的简写：**读取并执行 docs/HANDOFF-PROMPT.md 中的接手流程，以我追加的需求为本次任务。**
