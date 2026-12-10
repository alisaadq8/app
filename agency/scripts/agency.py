#!/usr/bin/env python3
"""The agency's production tracker: clients, ads, gates, approvals, spend and the board.

    python3 scripts/agency.py new-client <client> [--name "Brand name"]
    python3 scripts/agency.py new-ad <client> <ad> [--budget 600] [--ratio 9:16 --ratio 1:1] [--seconds 20]
                                     [--title "..."] [--mode quick|full] [--no-client-approval]
    python3 scripts/agency.py use <client> <ad>          set the active ad (used by the credit hooks)
    python3 scripts/agency.py approve <G1..G8> --by ali|client [--note "..."] [--force]
    python3 scripts/agency.py spend <credits> [--note "..."] [--client c --ad a]
    python3 scripts/agency.py stage <name>               set a free stage label (for example: learned, paused)
    python3 scripts/agency.py status [client] [--brief]
    python3 scripts/agency.py check                      validate the whole agency setup

Only the Python standard library is used, so it runs anywhere Python 3.8+ runs.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLIENTS = ROOT / "clients"
TEMPLATES = ROOT / "templates"
ACTIVE = CLIENTS / ".active.json"
LEDGER = ROOT / "ledger" / "generations.jsonl"

GATES = {
    "G1": "Brief",
    "G2": "Concept",
    "G3": "Treatment",
    "G4": "Key frames",
    "G5": "Drafts",
    "G6": "Finals",
    "G7": "Final cut",
    "G8": "Deliver",
}
CLIENT_GATES = {"G1", "G2", "G3", "G7"}  # gates a client signs off in a real agency
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def die(message: str):
    print(f"✗ {message}")
    sys.exit(1)


def check_slug(value: str, what: str):
    if not SLUG.match(value):
        die(f"{what} '{value}' must be lowercase letters, digits and dashes, e.g. air-roastery or 2026-12-mabkhara")


def ad_dir(client: str, ad: str) -> Path:
    return CLIENTS / client / "ads" / ad


def load_ad(client: str, ad: str) -> dict:
    path = ad_dir(client, ad) / "ad.json"
    if not path.exists():
        die(f"no ad {client}/{ad}")
    return json.loads(path.read_text(encoding="utf-8"))


def save_ad(data: dict):
    data["updated"] = now()
    path = ad_dir(data["client"], data["ad"]) / "ad.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def active() -> tuple:
    if not ACTIVE.exists():
        die("no active ad: run `agency.py use <client> <ad>` first")
    data = json.loads(ACTIVE.read_text(encoding="utf-8"))
    return data["client"], data["ad"]


def next_gate(data: dict):
    for gate in GATES:
        if data["gates"][gate]["status"] != "approved":
            return gate
    return None


def stage_label(data: dict) -> str:
    if data.get("stage_override"):
        return data["stage_override"]
    gate = next_gate(data)
    if gate is None:
        return "Delivered"
    status = data["gates"][gate]["status"]
    waiting = " (waiting for client)" if status == "ali_approved" else ""
    return f"{gate} {GATES[gate]}{waiting}"


# ---------- commands ----------

def cmd_new_client(args):
    check_slug(args.client, "client")
    folder = CLIENTS / args.client
    if folder.exists():
        die(f"client {args.client} already exists")
    shutil.copytree(TEMPLATES / "client", folder)
    for sub in ("assets", "research", "ads"):
        (folder / sub).mkdir(exist_ok=True)
    bible = folder / "brand-bible.md"
    bible.write_text(bible.read_text(encoding="utf-8").replace("{{BRAND}}", args.name or args.client), encoding="utf-8")
    print(f"✓ client created: clients/{args.client}/ (fill brand-bible.md, put files in assets/)")


def cmd_new_ad(args):
    check_slug(args.client, "client")
    check_slug(args.ad, "ad")
    if not (CLIENTS / args.client).exists():
        die(f"no client {args.client}: run new-client first")
    folder = ad_dir(args.client, args.ad)
    if folder.exists():
        die(f"ad {args.client}/{args.ad} already exists")
    shutil.copytree(TEMPLATES / "ad", folder)
    for sub in ("renders/frames", "renders/drafts", "renders/finals", "delivery", "qc"):
        (folder / sub).mkdir(parents=True, exist_ok=True)
    data = json.loads((folder / "ad.json").read_text(encoding="utf-8"))
    data.update(
        client=args.client,
        ad=args.ad,
        title=args.title or args.ad,
        mode=args.mode,
        budget_credits=args.budget,
        aspect_ratios=args.ratio or ["9:16"],
        duration_s=args.seconds,
        created=now(),
    )
    for gate in GATES:
        data["gates"][gate]["client_required"] = (gate in CLIENT_GATES) and not args.no_client_approval
    save_ad(data)
    print(f"✓ ad created: clients/{args.client}/ads/{args.ad}/ · budget {args.budget} credits · {', '.join(data['aspect_ratios'])} · {args.seconds}s")


def cmd_use(args):
    load_ad(args.client, args.ad)
    ACTIVE.write_text(json.dumps({"client": args.client, "ad": args.ad}) + "\n", encoding="utf-8")
    print(f"✓ active ad: {args.client}/{args.ad}")


def cmd_approve(args):
    client, ad = (args.client, args.ad) if args.client else active()
    data = load_ad(client, ad)
    gate = args.gate.upper()
    if gate not in GATES:
        die(f"unknown gate {gate}; use G1..G8")
    earlier = [g for g in GATES if g < gate and data["gates"][g]["status"] != "approved"]
    if earlier and not args.force:
        die(f"{', '.join(earlier)} not approved yet; approve in order or pass --force")
    entry = data["gates"][gate]
    entry["approvals"].append({"by": args.by, "at": now(), "note": args.note or ""})
    who = {a["by"] for a in entry["approvals"]}
    if "ali" in who and ("client" in who or not entry["client_required"]):
        entry["status"] = "approved"
    elif "ali" in who:
        entry["status"] = "ali_approved"
    else:
        entry["status"] = "client_approved"
    data.pop("stage_override", None)
    save_ad(data)
    print(f"✓ {gate} {GATES[gate]}: {entry['status']} · now at {stage_label(data)}")


def cmd_spend(args):
    client, ad = (args.client, args.ad) if args.client else active()
    data = load_ad(client, ad)
    data["spends"].append({"credits": args.credits, "note": args.note or "", "gate": next_gate(data), "at": now()})
    data["spent_credits"] = round(sum(s["credits"] for s in data["spends"]), 2)
    save_ad(data)
    budget = data["budget_credits"]
    line = f"✓ spent {args.credits} · total {data['spent_credits']} of {budget}"
    if budget and data["spent_credits"] > budget:
        line += f" · ⚠ OVER BUDGET by {round(data['spent_credits'] - budget, 2)}"
    elif budget and data["spent_credits"] > 0.8 * budget:
        line += " · ⚠ over 80% of budget"
    print(line)


def cmd_stage(args):
    client, ad = active()
    data = load_ad(client, ad)
    data["stage_override"] = args.name
    save_ad(data)
    print(f"✓ {client}/{ad} stage: {args.name}")


def all_ads(client_filter=None):
    if not CLIENTS.exists():
        return []
    ads = []
    for path in sorted(CLIENTS.glob("*/ads/*/ad.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if client_filter and data["client"] != client_filter:
            continue
        ads.append(data)
    return ads


def ledger_count(client, ad) -> int:
    if not LEDGER.exists():
        return 0
    count = 0
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if entry.get("client") == client and entry.get("ad") == ad and entry.get("category") == "paid":
            count += 1
    return count


def cmd_status(args):
    warning = market_warning()
    if warning:
        print(warning)
    ads = all_ads(args.client)
    current = json.loads(ACTIVE.read_text(encoding="utf-8")) if ACTIVE.exists() else {}
    clients = sorted(p.name for p in CLIENTS.iterdir() if p.is_dir()) if CLIENTS.exists() else []
    if not ads:
        if clients:
            print(f"Clients: {', '.join(clients)} · no ads yet. Start one with /brief <client> <request>.")
        else:
            print("No clients yet. Start with /client <client-slug> <website>.")
        return
    rows = []
    for data in ads:
        mark = "▶" if (current.get("client"), current.get("ad")) == (data["client"], data["ad"]) else " "
        spent, budget = data["spent_credits"], data["budget_credits"]
        money = f"{spent:g}/{budget:g}" + (" ⚠" if budget and spent > budget else "")
        rows.append((mark, data["client"], data["ad"], stage_label(data), money,
                     str(ledger_count(data["client"], data["ad"])), data["updated"][:10]))
    if args.brief:
        rows = [r for r in rows if not r[3].startswith("Delivered")] or rows[:3]
        print("Agency board (active ▶):")
    header = (" ", "client", "ad", "stage", "credits", "gens", "updated")
    widths = [max(len(str(r[i])) for r in rows + [header]) for i in range(len(header))]
    for row in [header] + rows:
        print("  ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row)).rstrip())


def market_age():
    """Days since library/market-updates.md was last reviewed, or None when unknown."""
    path = ROOT / "library" / "market-updates.md"
    match = re.search(r"Last reviewed: (\d{4}-\d{2}-\d{2})", path.read_text(encoding="utf-8")) if path.exists() else None
    if not match:
        return None
    reviewed = datetime.strptime(match.group(1), "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - reviewed).days


def market_warning():
    age = market_age()
    if age is None:
        return "⚠ library/market-updates.md has no 'Last reviewed' date: refresh it before the next brief"
    if age > 90:
        return f"⚠ market updates are {age} days old: search the latest platform changes before the next brief"
    return ""


# ---------- check ----------

def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    meta = {}
    for line in match.group(1).splitlines():
        if line and not line[0].isspace() and ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"')
    return meta


def yaml_risks(path: Path) -> list:
    """Unquoted header values that YAML would misread (a colon-space inside, or a leading [ { & * ! | > % @ `)."""
    match = re.match(r"^---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    risks = []
    for line in (match.group(1).splitlines() if match else []):
        if line and not line[0].isspace() and ":" in line:
            key, value = line.split(":", 1)
            value = value.strip()
            if value and value[0] not in "\"'" and (": " in value or value[0] in "[{&*!|>%@`"):
                risks.append(f"{path.relative_to(ROOT)}: quote the value of '{key}' (YAML would misread it)")
    return risks


def cmd_check(args):
    problems, notes = [], []
    claude = ROOT / ".claude"
    for path in sorted(claude.rglob("*.md")):
        if path.parent.name != "reference":
            problems += yaml_risks(path)

    agents = sorted((claude / "agents").glob("*.md"))
    for path in agents:
        meta = frontmatter(path)
        if meta.get("name") != path.stem:
            problems.append(f"agent {path.name}: name must be '{path.stem}'")
        if not meta.get("description"):
            problems.append(f"agent {path.name}: missing description")
        for ref in re.findall(r"\.claude/skills/([a-z0-9-]+)/", path.read_text(encoding="utf-8")):
            if not (claude / "skills" / ref / "SKILL.md").exists():
                problems.append(f"agent {path.name}: refers to missing skill {ref}")

    skills = sorted((claude / "skills").glob("*/SKILL.md"))
    for path in skills:
        meta = frontmatter(path)
        folder = path.parent.name
        desc = meta.get("description", "")
        if meta.get("name") != folder:
            problems.append(f"skill {folder}: name must be '{folder}'")
        if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
            problems.append(f"skill {folder}: description must be 1-1024 characters, no angle brackets ({len(desc)})")

    commands = sorted((claude / "commands").glob("*.md"))
    builtin = {"status", "help", "clear", "config", "cost", "model", "review", "init", "memory", "agents", "hooks"}
    for path in commands:
        if not frontmatter(path).get("description"):
            problems.append(f"command {path.name}: missing description")
        if path.stem in builtin:
            problems.append(f"command {path.name}: clashes with a built-in command")
        for ref in re.findall(r"`([a-z-]+)` agent|call(?:s)? `([a-z-]+)`", path.read_text(encoding="utf-8")):
            name = ref[0] or ref[1]
            if name and not (claude / "agents" / f"{name}.md").exists() and not (claude / "skills" / name).exists():
                notes.append(f"command {path.name} mentions `{name}` (not an agent or skill here; fine if it is a Higgsfield workflow)")

    try:
        settings = json.loads((claude / "settings.json").read_text(encoding="utf-8"))
        for event, groups in settings.get("hooks", {}).items():
            for group in groups:
                for hook in group.get("hooks", []):
                    for script in re.findall(r"scripts/[\w/]+\.py", hook.get("command", "")):
                        if not (ROOT / script).exists():
                            problems.append(f"settings.json {event}: missing {script}")
    except (OSError, ValueError) as error:
        problems.append(f".claude/settings.json: {error}")

    ignore = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").exists() else ""
    for needed in ("clients/", "ledger/"):
        if needed not in ignore:
            problems.append(f".gitignore must contain {needed} (client data stays private)")

    for path in ("client/brand-bible.md", "ad/ad.json", "ad/brief.md", "ad/treatment.md", "ad/shotlist.md",
                 "ad/prompts.md", "ad/qc.md", "site3d/package.json", "site3d/index.html", "site3d/src/config.js",
                 "site3d/src/main.js", "site3d/.gitignore"):
        if not (TEMPLATES / path).exists():
            problems.append(f"missing template {path}")

    guard = ROOT / "scripts" / "hooks" / "credit_guard.py"
    tests = {
        "mcp__Higgsfield__generate_video": "ask",
        "mcp__claude_ai_Higgsfield__tiktok_prepare_publish": "ask",
        "mcp__Higgsfield__estimate_video_cost": "allow",
        "mcp__ElevenLabs__creative_generate_speech": "ask",
        "mcp__Higgsfield__media_upload": None,
        "mcp__Supabase__execute_sql": None,
        "Bash": None,
    }
    for tool, expected in tests.items():
        event = json.dumps({"tool_name": tool, "tool_input": {"model": "seedance_2_5", "duration": 8}})
        out = subprocess.run([sys.executable, str(guard)], input=event, capture_output=True, text=True).stdout.strip()
        got = json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else None
        if got != expected:
            problems.append(f"credit guard: {tool} gave {got}, expected {expected}")

    warning = market_warning()
    if warning:
        notes.append(warning.lstrip("⚠ "))
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            notes.append(f"{tool} not found: media_qc.py needs it (install ffmpeg)")

    print(f"agents {len(agents)} · skills {len(skills)} · commands {len(commands)} · guard tests {len(tests)}")
    for note in notes:
        print(f"• {note}")
    if problems:
        for problem in problems:
            print(f"✗ {problem}")
        sys.exit(1)
    print("✓ agency setup is valid")


def main():
    parser = argparse.ArgumentParser(description="Agency production tracker")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("new-client")
    p.add_argument("client")
    p.add_argument("--name")
    p.set_defaults(func=cmd_new_client)

    p = sub.add_parser("new-ad")
    p.add_argument("client")
    p.add_argument("ad")
    p.add_argument("--budget", type=float, default=0)
    p.add_argument("--ratio", action="append")
    p.add_argument("--seconds", type=int, default=20)
    p.add_argument("--title")
    p.add_argument("--mode", choices=["quick", "full"], default="quick")
    p.add_argument("--no-client-approval", action="store_true", help="internal ad: only Ali approves")
    p.set_defaults(func=cmd_new_ad)

    p = sub.add_parser("use")
    p.add_argument("client")
    p.add_argument("ad")
    p.set_defaults(func=cmd_use)

    p = sub.add_parser("approve")
    p.add_argument("gate")
    p.add_argument("--by", choices=["ali", "client"], required=True)
    p.add_argument("--note")
    p.add_argument("--force", action="store_true")
    p.add_argument("--client")
    p.add_argument("--ad")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("spend")
    p.add_argument("credits", type=float)
    p.add_argument("--note")
    p.add_argument("--client")
    p.add_argument("--ad")
    p.set_defaults(func=cmd_spend)

    p = sub.add_parser("stage")
    p.add_argument("name")
    p.set_defaults(func=cmd_stage)

    p = sub.add_parser("status")
    p.add_argument("client", nargs="?")
    p.add_argument("--brief", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("check")
    p.set_defaults(func=cmd_check)

    args = parser.parse_args()
    if getattr(args, "client", None) and getattr(args, "ad", None) is None and args.command in ("approve", "spend"):
        die("pass both --client and --ad, or neither to use the active ad")
    args.func(args)


if __name__ == "__main__":
    main()
