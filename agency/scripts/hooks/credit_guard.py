#!/usr/bin/env python3
"""PreToolUse hook: ask Ali before any paid or publishing call to Higgsfield, ElevenLabs or Comfy.

Reads the hook event on stdin and prints a permission decision:
  paid / publish / unknown tools -> "ask" with a reason in Gulf Arabic (cost, settings, budget)
  read-only tools                 -> "allow" (no prompt for quotes, lists, estimates)
  other tools                     -> no output (the normal permission rules apply)
"""
import json
import sys

from tool_policy import active_ad, classify, summarize

REASONS = {
    "paid": "💳 هذي الخطوة تصرف كريدت",
    "publish": "⚠️ هذي الخطوة تنشر أو تربط حساب أو تحذف أو تتصل بأحد",
    "unknown": "❔ أداة ما أعرف إذا تصرف كريدت أو تغيّر حسابك",
}


def decide(event: dict):
    tool = event.get("tool_name", "")
    category = classify(tool)
    if category is None or category == "safe_write":
        return None
    if category == "free":
        return {"permissionDecision": "allow", "permissionDecisionReason": "قراءة فقط، ما تصرف كريدت"}
    parts = [REASONS[category], tool.split("__")[-1]]
    params = summarize(event.get("tool_input"))
    if params:
        parts.append(params)
    ad = active_ad()
    if ad and category == "paid":
        line = f"الإعلان: {ad['client']}/{ad['ad']} · المصروف {ad['spent']:g} من {ad['budget']:g}"
        if ad["budget"] and ad["spent"] >= ad["budget"]:
            line += " · ⚠ خلصت الميزانية"
        parts.append(line)
    elif category == "paid":
        parts.append("ما فيه إعلان نشط: شغّل agency.py use قبل الصرف")
    if category == "publish":
        parts.append("وافق بس إذا علي قال إيه صريحة لهالخطوة بالذات")
    else:
        parts.append("وافق بس إذا علي شاف السعر وقال إيه")
    return {"permissionDecision": "ask", "permissionDecisionReason": " | ".join(parts)}


def main():
    try:
        event = json.load(sys.stdin)
        decision = decide(event)
    except Exception as error:  # never let a broken guard wave a paid call through
        decision = {"permissionDecision": "ask", "permissionDecisionReason": f"فحص الكريدت تعطل ({error}). تأكد بنفسك."}
    if decision:
        decision["hookEventName"] = "PreToolUse"
        print(json.dumps({"hookSpecificOutput": decision}, ensure_ascii=False))


if __name__ == "__main__":
    main()
