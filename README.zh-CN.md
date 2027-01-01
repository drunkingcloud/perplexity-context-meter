# Perplexity Context Meter

[![Tests](https://github.com/drunkingcloud/perplexity-context-meter/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/drunkingcloud/perplexity-context-meter/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/drunkingcloud/perplexity-context-meter)](https://github.com/drunkingcloud/perplexity-context-meter/releases/latest)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[English](README.md) | 简体中文

无需安装插件，用一条 Python 命令就能查看 Perplexity Computer 会话中，用户输入、正式回复、过程说明和工具详情各占多少 Token。也可以选装个人 Skill，让 AI 根据统计结果和任务进度判断是否值得换会话。

**统计对象是可导出的历史记录，不是模型当前的上下文占用。** 默认的 80,000 Token 是可调整的提醒阈值，不是 Perplexity 的窗口上限。本项目由社区独立开发，非官方产品。

## 快速开始

准备 Python 3.10 或更高版本，并登录有权访问目标会话的 [Perplexity 官方 CLI](https://github.com/perplexityai/perplexity)。以下示例使用 Windows PowerShell。首次使用需要安装依赖并缓存 [tiktoken](https://github.com/openai/tiktoken) 词表：

```powershell
git clone https://github.com/drunkingcloud/perplexity-context-meter.git
cd perplexity-context-meter
python -m pip install -r requirements.txt
python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"
```

在 PowerShell 中运行下方命令，按提示粘贴会话链接。格式为 `https://www.perplexity.ai/computer/tasks/<uuid>`，不要附带查询参数或页面锚点。

```powershell
$url = Read-Host "Computer task URL"
```

以下两条命令任选其一：第一条显示终端报告；第二条将软预算改为 60,000，并输出 JSON。

```powershell
python -B context-meter/scripts/meter.py "$url"
python -B context-meter/scripts/meter.py "$url" --budget 60000 --json
```

## 如何解读报告

以下节选使用虚构数据：

```text
Exported history [######..............] 24,000 / 80,000 (30.0% of soft budget, not live context)
user           1,200 tokens    5.0%  (6 items)
answer        10,800 tokens   45.0%  (6 items)
note             240 tokens    1.0%  (2 items)
detail        11,760 tokens   49.0%  (18 items)
```

示例中，工具详情占可导出 Token 的近一半。如果你正在排查程序错误，可以先在本地筛选日志，只把相关片段交给模型。即使进度超过 100%，也只表示超过了自设预算，并不意味着模型窗口已满。

- **统计口径**：按记录 ID 去重，用 `o200k_base` 逐条分词。结构化工具详情按紧凑 JSON 计数。缺少详情的工具步骤只计次数，不增加 Token。
- **增长趋势**：展示最近五轮，另计算最近五个有非空正式回复的轮次均值。未答轮次可能尚未导出完整。工具按次数列出前 12 类，其余合并。
- **数据边界**：不统计来源卡片、隐藏指令和未导出内容。不能据此推算自动压缩次数、缓存命中率或计费 Token。积分单独显示 CLI 返回值。

## 可选：安装个人 Skill

从[最新版本](https://github.com/drunkingcloud/perplexity-context-meter/releases/latest)下载 `context-meter.zip`，或在仓库根目录打包 [Skill](context-meter/SKILL.md) 和内置脚本：

```powershell
python -m zipfile -c context-meter.zip context-meter
```

将 ZIP 导入 [我的 Skills](https://www.perplexity.ai/computer/skills)。在具备上述运行环境的设备会话中说 **“执行上下文审计”**，或发送 `/ctx` 获取简报。后者是提示词，不是内置斜杠命令。独立脚本只统计数据，Skill 负责解释和提出交接建议。修改源码后需重新打包并更新已安装的副本。

## 隐私与故障排查

[官方会话命令](https://github.com/perplexityai/perplexity/blob/main/docs/reference/cli-commands.md)（`show`、`usage`、`export`）可能联网。脚本核验链接和会话标识，在内存中处理记录，分词阶段禁止联网。输出只含汇总，不含原始消息。提交问题反馈时请勿附上私人会话链接或导出文件。

- **找不到 CLI**：Windows 优先检查 `%LOCALAPPDATA%\perplexity\cli\current\perplexity.exe`，再查 PATH。其他系统请将 `perplexity` 加入 PATH。
- **词表不可用**：使用同一用户及同一 Python 解释器，重新执行缓存词表的命令。
- **会话标识不匹配**：重新复制规范会话链接。脚本会停止，不会猜测你最近使用的会话。

## 测试

运行 `python -B -m unittest discover -s tests -v`。测试使用合成数据，无需登录真实账号。

## 开发与交接

换到新会话时，复制[接手提示词](docs/HANDOFF-PROMPT.md)即可，无需旧聊天记录。未追加任务时，Agent 默认只核验项目状态、运行基础测试并提出建议。

| 目标 | 文档入口 |
| --- | --- |
| 接续开发 | [Agent 工作规则](AGENTS.md) · [交接状态](docs/HANDOFF.md) |
| 核对统计口径和 JSON 字段 | [架构与数据流](docs/ARCHITECTURE.md) |
| 提交改动 | [贡献指南](CONTRIBUTING.md) · [候选路线图](docs/ROADMAP.md) |
| 报告敏感问题 | [安全与隐私](SECURITY.md) |
| 查看或发布版本 | [更新记录](CHANGELOG.md) · [发布清单](docs/RELEASING.md) |

## 许可证

[MIT](LICENSE) © 2027 drunkingcloud。
