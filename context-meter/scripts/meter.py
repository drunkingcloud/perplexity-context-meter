"""Read-only Perplexity Computer transcript meter."""
import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ENCODING = "o200k_base"
FIELDS = {"user_message": "user", "answer_markdown": "answer",
          "note": "note", "step": "detail"}


class AuditError(Exception):
    pass


def session_id(url):
    match = re.fullmatch(
        r"https://(?:www\.)?perplexity\.ai/computer/tasks/"
        r"([a-f0-9]{8}-(?:[a-f0-9]{4}-){3}[a-f0-9]{12})/?", url)
    if not match:
        raise AuditError("Expected a canonical Computer task URL (without query or fragment).")
    return match[1]


def collect(url):
    sid = session_id(url)
    win = Path(os.environ.get("LOCALAPPDATA", "")) / "perplexity/cli/current/perplexity.exe"
    cli = str(win) if os.name == "nt" and win.is_absolute() and win.is_file() else shutil.which("perplexity")
    if not cli:
        raise AuditError("Official Perplexity CLI not found.")

    def request(action):
        exporting = action == "export"
        flags = ["--format", "jsonl"] if exporting else ["--json"]
        proc = subprocess.run([cli, "computer", "session", action, sid, *flags],
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=90)
        if proc.returncode:
            raise AuditError(f"CLI {action} failed. Check CLI version, login and access.")
        data = proc.stdout.decode("utf-8-sig")
        if exporting:
            return [json.loads(line) for line in data.split("\n") if line.strip()]
        return json.loads(data)

    info = request("show")
    if session_id(info["web_url"]) != sid:
        raise AuditError("Session URL mismatch.")
    usage = request("usage")
    rows = request("export")
    verify(sid, info, usage, rows)
    return info, usage, rows


def verify(sid, info, usage, rows):
    ids = {sid, info["id"]}
    tasks = [x for x in rows if x["type"] == "task"]
    if not info["id"] or usage.get("id") not in ids or len(tasks) != 1:
        raise AuditError("Inconsistent session metadata.")
    if tasks[0].get("task_id", tasks[0].get("id")) not in ids:
        raise AuditError("Export identity mismatch.")
    if any(x.get("task_id", sid) not in ids for x in rows):
        raise AuditError("Unexpected session in export.")


def offline_encoder():
    def deny_network(event, args):
        if event.startswith("socket.") or event == "subprocess.Popen":
            raise PermissionError("Offline phase")
    sys.addaudithook(deny_network)
    try:
        import tiktoken
        return tiktoken.get_encoding(ENCODING)
    except Exception:
        raise AuditError("Check tiktoken installation and local o200k_base cache.") from None


def summarize(rows, enc, budget):
    counts, tokens, tools = Counter(), Counter(), Counter()
    turns = defaultdict(Counter)
    seen = set()
    for x in rows:
        if x["type"] not in ("turn", "item"):
            continue
        turn = turns[int(x["turn"])]
        if x["type"] == "turn":
            continue
        key = x.get("id")
        if key and key in seen:
            continue
        if key:
            seen.add(key)
        kind = FIELDS.get(x.get("kind"))
        if not kind:
            continue
        counts[kind] += 1
        if kind == "detail":
            tools[x.get("tool_name") or "unknown"] += 1
            turn["steps"] += 1
            value = x.get("detail")
            if value is None or value == "":
                counts["missing_detail"] += 1
                continue
        else:
            value = x.get("markdown") or x.get("text") or ""
        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        size = len(enc.encode_ordinary(value))
        tokens[kind] += size
        turn["tokens"] += size
        if kind == "answer" and size:
            turn["answered"] = 1

    total = sum(tokens.values())
    history, answered, cumulative = [], [], 0
    for i, t in sorted(turns.items()):
        cumulative += t["tokens"]
        if t["answered"]:
            answered.append(t["tokens"])
        history.append(dict(turn=i, added=t["tokens"], cumulative=cumulative,
                            steps=t["steps"], answered=bool(t["answered"])))
    recent = answered[-5:]
    return dict(encoding=ENCODING, total=total, soft_budget=budget,
                percent=round(100 * total / budget, 2),
                categories={k: dict(tokens=tokens[k], count=counts[k],
                                    share=round(100*tokens[k]/max(total, 1), 1))
                            for k in FIELDS.values()},
                tools=dict(tools.most_common(12)), missing_details=counts["missing_detail"],
                other_steps=sum(v for _, v in tools.most_common()[12:]),
                answered=len(answered), unanswered=len(turns)-len(answered),
                mean_last5_answered=round(sum(recent)/len(recent), 1) if recent else None,
                recent=history[-5:])


def display(r):
    print(f"{r['model']} / {r['effort']} | credits: {r['credits']} ({r['coverage']})")
    filled = min(20, int(r['percent'] / 5))
    print(f"Exported history [{filled*'#'}{(20-filled)*'.'}] {r['total']:,} / "
          f"{r['soft_budget']:,} ({r['percent']}% of soft budget, not live context)")
    for k, v in r["categories"].items():
        print(f"{k:10} {v['tokens']:>9,} tokens  {v['share']:>5}%  ({v['count']} items)")
    print("Tools:", r["tools"], "Other:", r["other_steps"], "Missing details:", r["missing_details"])
    print("Answered:", r["answered"], "Unanswered:", r["unanswered"],
          "Last 5 answered mean:", r["mean_last5_answered"])
    for t in r["recent"]:
        print("Turn {turn}: +{added} = {cumulative}, steps {steps}, answered {answered}".format(**t))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--budget", type=int, default=80000)
    args = parser.parse_args()
    if args.budget <= 0:
        parser.error("Budget must be positive.")
    try:
        info, usage, rows = collect(args.url)
        report = summarize(rows, offline_encoder(), args.budget)
        report.update(model=info.get("model"), effort=info.get("effort"),
                      credits=usage.get("credits"), coverage=usage.get("covered_by"),
                      status=info.get("status"))
        if args.json:
            print(json.dumps(report, separators=(",", ":")))
        else:
            display(report)
    except AuditError as exc:
        sys.exit(str(exc))
    except Exception as exc:
        sys.exit(f"Audit failed ({type(exc).__name__}). Check CLI output format and environment.")


if __name__ == "__main__":
    main()
