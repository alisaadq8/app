"""Classify MCP tool calls of paid creative services for the credit guard and the generation log.

Categories:
  publish    publishes, connects an account, shares, deletes, cancels or calls someone: always ask
  paid       spends credits: always ask
  free       read-only (list, get, show, estimate, quote...): allowed without a prompt
  safe_write free account writes (uploads, folders, elements, projects): normal permission flow
  unknown    a guarded tool we can't classify: ask, to be safe
None means the tool is not from a guarded service and the hooks stay out of the way.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUARDED_SERVERS = re.compile(r"higgsfield|elevenlabs|comfy", re.I)

PUBLISH_TOKENS = {
    "publish", "unpublish", "connect", "reconnect", "share", "sharing", "deploy", "enroll", "join",
    "participate", "contest", "delete", "archive", "trash", "cancel", "renew", "disable", "pause",
    "outbound", "remove",
}
PUBLISH_PHRASES = ("meta_ads_write", "batch_call", "select_workspace", "update_preferences")
PAID_TOKENS = {
    "generate", "render", "export", "upscale", "reframe", "outpaint", "execute", "invoke", "run",
    "train", "rent", "separate", "build", "dubbing", "enhance", "transcribe", "design", "submit",
    "exec", "lipsync", "predictor",
}
PAID_PHRASES = (
    "remove_background", "motion_control", "voice_change", "virality", "create_voice", "analysis_create",
    "edit_image", "job_start", "download_sound_effect", "soul_train", "build_ai_influencer",
)
FREE_TOKENS = {
    "list", "get", "show", "search", "estimate", "quote", "inspect", "preview", "explore", "describe",
    "read", "check", "balance", "wait", "display", "transactions", "credits", "usage", "members",
    "prepare", "trending", "accounts", "logs", "presets", "prices", "status", "schema", "guide",
    "resolve",
}
FREE_EXACT = {"tiktok_publish_status", "meta_ads_tools", "get_more_tools", "show_result"}
SAFE_WRITES = {
    "media_upload", "media_confirm", "media_import_url", "media_upload_widget", "create_folder",
    "move_folder", "rename_folder", "elements_create", "elements_update", "elements_assign",
    "elements_organize", "create_project", "update_project", "attach_project_asset", "copy_project_asset",
    "move_project_asset", "editing_room_create_project", "editing_room_save_timeline",
    "editing_room_save_trim", "editing_room_set_cuts", "open_editing_room", "open_canvas", "canvas_create",
    "canvas_add", "canvas_update", "canvas_remove", "ads_studio_create_brand", "ads_studio_add_product",
    "ads_studio_update_product", "creative_create_flow", "creative_add_flow_node",
    "creative_add_flow_asset_node", "creative_connect_flow_nodes", "creative_attach_reference_file",
}

# Parameters worth showing in a permission prompt and keeping in the log.
KEY_PARAMS = (
    "model", "mode", "duration", "resolution", "quality", "aspect_ratio", "batch_size", "count", "draft",
    "draft_job_id", "genre", "preset", "preset_id", "voice_id", "target_language", "style_id",
)


def split(tool_name: str):
    """mcp__<server>__<tool> -> (server, tool); anything else -> (None, None)."""
    if not tool_name.startswith("mcp__"):
        return None, None
    parts = tool_name.split("__")
    if len(parts) < 3:
        return None, None
    return "__".join(parts[1:-1]), parts[-1]


def classify(tool_name: str):
    server, tool = split(tool_name or "")
    if not server or not GUARDED_SERVERS.search(server):
        return None
    name = tool.lower()
    tokens = set(name.split("_"))
    if name in FREE_EXACT:
        return "free"
    if name in SAFE_WRITES:
        return "safe_write"
    if any(p in name for p in PAID_PHRASES):
        return "paid"
    if tokens & PUBLISH_TOKENS or any(p in name for p in PUBLISH_PHRASES):
        return "publish"
    if tokens & PAID_TOKENS:
        return "paid"
    if tokens & FREE_TOKENS:
        return "free"
    return "unknown"


def summarize(tool_input) -> str:
    """Short 'key=value' summary of the parameters that decide the cost."""
    found = {}

    def walk(node, depth=0):
        if depth > 3 or len(found) >= 8:
            return
        if isinstance(node, dict):
            for key, value in node.items():
                if key in KEY_PARAMS and not isinstance(value, (dict, list)) and key not in found:
                    found[key] = value
                elif isinstance(value, (dict, list)):
                    walk(value, depth + 1)
        elif isinstance(node, list):
            if any(isinstance(item, dict) for item in node):
                found.setdefault("items", len(node))
            for item in node[:20]:
                walk(item, depth + 1)

    walk(tool_input or {})
    return " · ".join(f"{k}={v}" for k, v in found.items())


def active_ad():
    """The ad set with `agency.py use`, with its budget state, or None."""
    try:
        active = json.loads((ROOT / "clients" / ".active.json").read_text(encoding="utf-8"))
        ad_file = ROOT / "clients" / active["client"] / "ads" / active["ad"] / "ad.json"
        ad = json.loads(ad_file.read_text(encoding="utf-8"))
        return {
            "client": active["client"],
            "ad": active["ad"],
            "spent": ad.get("spent_credits", 0),
            "budget": ad.get("budget_credits", 0),
        }
    except (OSError, KeyError, ValueError):
        return None
