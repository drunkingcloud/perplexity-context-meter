# Perplexity Context Meter

无需插件的 Perplexity Computer 会话统计工具。只读指定会话，用本地 tiktoken 统计可导出历史。可以单独运行，也可把 `context-meter/` 作为个人 Skill 安装。非官方项目。

## 设计与边界

显式会话链接 → 官方 CLI 的 show、usage、export → 核验公开链接及内部 ID → 内存中去重 → 离线分词 → 仅输出统计。CLI 可能联网；不保存会话，不使用 last，不查询其他会话。不要把私人导出或真实运行结果提交到仓库。

按条目分别计算用户文本、正式回复、过程说明和步骤详情（对象按紧凑 JSON），不计算来源卡片、未导出内容及系统信息。最近五个带正式回复的轮次用于计算均值；无回复不等于一定在运行。80,000 是提醒交接的个人软预算，不是模型窗口。统计不代表实时上下文、真实计费或缓存命中。

## 快速运行

需要 Python 3.10+、已登录的 [官方 CLI](https://github.com/perplexityai/perplexity) 和 [tiktoken](https://github.com/openai/tiktoken)。在项目根目录运行，前两步仅首次准备环境时需要：

~~~powershell
python -m pip install -r requirements.txt
python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"
python -B context-meter/scripts/meter.py "<替换为当前 Computer 会话完整 URL>"
~~~

加 `--json` 输出机器可读摘要，`--budget 60000` 可改软预算。CLI 不在 PATH 时，Windows 自动查找本机默认安装位置。脚本禁止在统计阶段下载词表。若缓存被清理，在同一 Python 环境重新执行第二步。

## Skill 与测试

~~~powershell
python -B -m unittest discover -s tests -v
python -m zipfile -c context-meter.zip context-meter
~~~

将 ZIP 导入个人 Skills，在具备上述环境的设备会话说“执行上下文审计”。更新仓库文件不会自动更新已安装的副本。命令参考：[会话 CLI](https://github.com/perplexityai/perplexity/blob/main/docs/reference/cli-commands.md)。
