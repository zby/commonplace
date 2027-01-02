#!/usr/bin/env python3
"""Check what each worker opened, and print a run-log table. Launches nothing.

Opus: every tool call in the Claude Code transcript must read the launch's own
prompt or brief, or write its answer. Codex: every shell command in the launch
log must stay inside the launch directory; a relative path can be flagged
wrongly, so read flagged commands. Other harnesses are reported as unaudited.
Transcripts are private: never copy them into the repository.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

from common import ROOT, answered, state

TRANSCRIPTS = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
SEARCH = re.compile(r"\b(rg|grep|git|find|ls|commonplace\S*)\b")


def claude(log, result):
    launch, bad = log.parent, []
    transcript = TRANSCRIPTS / f"{result['session_id']}.jsonl"
    if not transcript.exists():
        return ["no transcript"]
    reads = {str(launch / "prompt.txt"), str(launch / "inputs/brief.md")}
    answer = str(launch / "writable/outputs/answer.md")
    for line in transcript.read_text().splitlines():
        m = json.loads(line).get("message") or {}
        if m.get("role") != "assistant" or not isinstance(m.get("content"), list):
            continue
        for b in m["content"]:
            if b.get("type") == "tool_use":
                path = b["input"].get("file_path")
                if not (b["name"] == "Read" and path in reads or b["name"] == "Write" and path == answer):
                    bad.append(f"{b['name']} {path or ''}".strip())
    return bad


def codex(log, events):
    bad = []
    for e in events:
        item = e.get("item", {})
        if e.get("type") != "item.completed":
            continue
        if item.get("type") == "command_execution":
            rest = item["command"].replace(str(log.parent), "")
            if str(Path.home()) in rest or SEARCH.search(rest):
                bad.append("check by hand: " + rest[:160].replace("\n", " "))
        elif item.get("type") not in ("agent_message", "reasoning", "tool_call", "file_change"):
            bad.append(str(item.get("type")))
    return bad


def audit(attempt):
    """Return (problems, cost in dollars or None)."""
    if not attempt.get("run_dir"):
        return ["no run directory"], None
    logs = sorted((ROOT / attempt["run_dir"]).glob("calls/launches/*/stdout.log"))
    problems, cost = [] if logs else ["no launch log"], None
    for log in logs:
        text = log.read_text()
        try:
            result = json.loads(text)
        except json.JSONDecodeError:
            result = None
        if isinstance(result, dict) and "session_id" in result and "total_cost_usd" in result:
            problems += claude(log, result)
            cost = (cost or 0) + result["total_cost_usd"]
            continue
        try:
            events = [json.loads(x) for x in text.splitlines() if x.strip()]
        except json.JSONDecodeError:
            events = []
        if any(e.get("type") == "turn.completed" for e in events):
            problems += codex(log, events)
        else:
            problems.append("unaudited harness")
    return problems, cost


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run", type=Path)
    a = ap.parse_args()
    total, launches, flagged, changed = 0, 0, 0, set()
    print("| Cell | Status | Model | Seconds | $ | Audit | Run directory | Reply SHA-256 |")
    print("|---|---|---|---:|---:|---|---|---|")
    for cell, attempts in state(a.run).items():
        for t in attempts:
            problems, cost = audit(t)
            if not answered(t):
                problems.append("not answered")
            launches += 1
            total += cost or 0
            flagged += bool(problems)
            changed |= set(t.get("changes") or [])
            sha = hashlib.sha256((t.get("answer") or "").encode()).hexdigest()
            note = "; ".join(problems).replace("|", "\\|") or "clean"
            price = f"{cost:.2f}" if cost is not None else "–"
            print(f"| {cell} | {t['status']} | {t.get('model')} | {t['seconds']} | {price} | {note} "
                  f"| `{Path(t.get('run_dir') or '-').name}` | `{sha}` |")
    print(f"\n{launches} launches; priced cost ${total:.2f}; {flagged} to check.")
    print("\nFiles that changed in the checkout meanwhile; confirm that other sessions own them:\n")
    print("\n".join(f"- `{c}`" for c in sorted(changed)) or "- none")
