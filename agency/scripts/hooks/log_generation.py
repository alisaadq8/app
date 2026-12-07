#!/usr/bin/env python3
"""PostToolUse hook: log every paid, publishing or unclassified call to ledger/generations.jsonl.

Each line: time, client, ad, tool, category, key settings, job ids and any credit figures in the response.
The log is the audit trail for budgets and for billing clients. It never blocks anything.
"""
import json
import sys
from datetime import datetime, timezone

from tool_policy import ROOT, active_ad, classify, summarize

ID_KEYS = {"id", "job_id", "job_set_id", "jobs", "media_id", "run_id", "prompt_id", "draft_job_id"}


def scan(node, ids, credits, depth=0):
    """Collect job ids and numeric credit/cost fields from a tool response of any shape."""
    if depth > 6:
        return
    if isinstance(node, str):
        stripped = node.strip()
        if stripped[:1] in "{[":
            try:
                scan(json.loads(stripped), ids, credits, depth + 1)
            except ValueError:
                pass
        return
    if isinstance(node, dict):
        for key, value in node.items():
            low = key.lower()
            if low in ID_KEYS and isinstance(value, str) and len(ids) < 20:
                ids.append(value)
            elif ("credit" in low or "cost" in low) and isinstance(value, (int, float)) and len(credits) < 10:
                credits[key] = value
            else:
                scan(value, ids, credits, depth + 1)
    elif isinstance(node, list):
        for item in node[:50]:
            scan(item, ids, credits, depth + 1)


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    tool = event.get("tool_name", "")
    category = classify(tool)
    if category not in ("paid", "publish", "unknown"):
        return
    ids, credits = [], {}
    scan(event.get("tool_response"), ids, credits)
    ad = active_ad() or {}
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "client": ad.get("client"),
        "ad": ad.get("ad"),
        "tool": tool.split("__")[-1],
        "server": tool.split("__")[1] if tool.count("__") >= 2 else "",
        "category": category,
        "settings": summarize(event.get("tool_input")),
        "ids": ids,
        "credits_reported": credits,
        "agent": event.get("agent_type"),
    }
    ledger = ROOT / "ledger"
    ledger.mkdir(exist_ok=True)
    with open(ledger / "generations.jsonl", "a", encoding="utf-8") as log:
        log.write(json.dumps(entry, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
