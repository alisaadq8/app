#!/usr/bin/env python3
"""Technical QC for ad videos and images with ffmpeg: specs, loudness, contact sheets, safe zones, frames.

    python3 scripts/media_qc.py info <file>
    python3 scripts/media_qc.py loudness <file>
    python3 scripts/media_qc.py sheet <file> [--count 12] [--cols 4]
    python3 scripts/media_qc.py frames <file> --times 0.5,1,2.5
    python3 scripts/media_qc.py zones <file> [--platform vertical|tiktok|reels] [--time 1.5]
    python3 scripts/media_qc.py all <file> [--spec <ad folder>/ad.json] [--platform vertical]

Outputs go to a `qc/` folder next to the file's ad folder (or next to the file).
Claude reads the PNG/JPG outputs to judge frames; the numbers are checked against the spec.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Areas covered by platform buttons and captions, as fractions of the frame (approximate: UIs change).
SAFE_ZONES = {
    "vertical": {"top": 0.14, "bottom": 0.25, "left": 0.06, "right": 0.14},  # safe for TikTok, Reels and Shorts together
    "tiktok": {"top": 0.08, "bottom": 0.25, "left": 0.05, "right": 0.14},
    "reels": {"top": 0.14, "bottom": 0.22, "left": 0.05, "right": 0.12},
}
LOUDNESS_TARGET = -14.0  # LUFS integrated, common for social and online video
LOUDNESS_TOLERANCE = 1.5
TRUE_PEAK_MAX = -1.0  # dBTP


def need_ffmpeg():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("ffmpeg and ffprobe are required: install ffmpeg first")


def run(cmd) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def out_dir(file: Path) -> Path:
    """<ad>/qc when the file sits in an ad folder (delivery/ or renders/...), else <file folder>/qc."""
    for parent in file.resolve().parents:
        if (parent / "ad.json").exists():
            target = parent / "qc"
            break
    else:
        target = file.resolve().parent / "qc"
    target.mkdir(parents=True, exist_ok=True)
    return target


def probe(file: Path) -> dict:
    result = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(file)])
    if result.returncode != 0:
        sys.exit(f"ffprobe failed: {result.stderr.strip()}")
    data = json.loads(result.stdout)
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    info = {"file": file.name, "duration": round(float(data["format"].get("duration", 0) or 0), 2)}
    if video:
        width, height = int(video["width"]), int(video["height"])
        num, den = (video.get("avg_frame_rate") or "0/1").split("/")
        info.update(
            width=width,
            height=height,
            ratio=ratio_name(width, height),
            fps=round(float(num) / float(den), 2) if float(den) else 0,
            video_codec=video.get("codec_name"),
        )
    info["audio"] = bool(audio)
    if audio:
        info["audio_codec"] = audio.get("codec_name")
    return info


def ratio_name(width: int, height: int) -> str:
    known = {"9:16": 9 / 16, "16:9": 16 / 9, "1:1": 1.0, "4:5": 0.8, "3:4": 0.75, "4:3": 4 / 3, "21:9": 21 / 9, "2:3": 2 / 3}
    value = width / height
    name, ref = min(known.items(), key=lambda item: abs(item[1] - value))
    return name if abs(ref - value) < 0.02 else f"{width}:{height}"


def is_video(info: dict) -> bool:
    return info.get("duration", 0) > 0.2 and "fps" in info


def loudness(file: Path) -> dict:
    result = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(file), "-af",
                  f"loudnorm=I={LOUDNESS_TARGET}:TP={TRUE_PEAK_MAX}:LRA=11:print_format=json", "-f", "null", "-"])
    text = result.stderr
    start, end = text.rfind("{"), text.rfind("}")
    if start == -1 or end == -1:
        return {"error": "no audio or could not measure"}
    data = json.loads(text[start:end + 1])
    integrated, peak = float(data["input_i"]), float(data["input_tp"])
    return {
        "integrated_lufs": integrated,
        "true_peak_dbtp": peak,
        "range_lu": float(data["input_lra"]),
        "loudness_ok": abs(integrated - LOUDNESS_TARGET) <= LOUDNESS_TOLERANCE,
        "peak_ok": peak <= TRUE_PEAK_MAX,
    }


def grab(file: Path, time: float, target: Path, label: str = "") -> bool:
    """Save one frame at `time` seconds; label it with the timecode when drawtext is available."""
    base = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{time:.3f}", "-i", str(file), "-frames:v", "1"]
    if label:
        text = label.replace(":", r"\:")
        labelled = run(base + ["-vf", f"drawtext=text='{text}':x=20:y=20:fontsize=h/24:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8", str(target)])
        if labelled.returncode == 0 and target.exists():
            return True
    plain = run(base + [str(target)])
    return plain.returncode == 0 and target.exists()


def cmd_frames(file: Path, times, folder: Path = None) -> list:
    folder = folder or out_dir(file)
    saved = []
    for time in times:
        target = folder / f"{file.stem}_t{time:06.2f}.png"
        if grab(file, time, target, f"{time:.2f}s"):
            saved.append(target)
    return saved


def cmd_sheet(file: Path, count: int = 12, cols: int = 4) -> Path:
    info = probe(file)
    if not is_video(info):
        sys.exit("contact sheets need a video file")
    duration = info["duration"]
    times = [duration * (i + 0.5) / count for i in range(count)]
    rows = -(-count // cols)
    target = out_dir(file) / f"{file.stem}_sheet.jpg"
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for index, time in enumerate(times):
            grab(file, time, tmp_dir / f"f{index:03d}.png", f"{time:.1f}s")
        width = 360 if info["width"] <= info["height"] else 480
        result = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", "1", "-i", str(tmp_dir / "f%03d.png"),
                      "-vf", f"scale={width}:-2,tile={cols}x{rows}:padding=6:margin=6:color=black", "-frames:v", "1",
                      "-q:v", "3", str(target)])
    if result.returncode != 0:
        sys.exit(f"contact sheet failed: {result.stderr.strip()}")
    return target


def cmd_zones(file: Path, platform: str = "vertical", time: float = None) -> Path:
    zones = SAFE_ZONES[platform]
    info = probe(file)
    folder = out_dir(file)
    target = folder / f"{file.stem}_zones_{platform}{'' if time is None else f'_t{time:05.1f}'}.png"
    source = file
    with tempfile.TemporaryDirectory() as tmp:
        if is_video(info):
            moment = time if time is not None else min(1.5, info["duration"] / 2)
            source = Path(tmp) / "frame.png"
            if not grab(file, moment, source):
                sys.exit("could not read a frame")
        boxes = [
            f"drawbox=x=0:y=0:w=iw:h=ih*{zones['top']}:color=red@0.35:t=fill",
            f"drawbox=x=0:y=ih*(1-{zones['bottom']}):w=iw:h=ih*{zones['bottom']}:color=red@0.35:t=fill",
            f"drawbox=x=0:y=0:w=iw*{zones['left']}:h=ih:color=red@0.35:t=fill",
            f"drawbox=x=iw*(1-{zones['right']}):y=0:w=iw*{zones['right']}:h=ih:color=red@0.35:t=fill",
            f"drawbox=x=iw*{zones['left']}:y=ih*{zones['top']}:w=iw*(1-{zones['left']}-{zones['right']}):"
            f"h=ih*(1-{zones['top']}-{zones['bottom']}):color=lime@0.9:t=4",
        ]
        result = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(source), "-vf", ",".join(boxes),
                      "-frames:v", "1", str(target)])
    if result.returncode != 0:
        sys.exit(f"safe-zone overlay failed: {result.stderr.strip()}")
    return target


def check_spec(info: dict, spec: dict) -> list:
    """Compare the file with the ad's plan (ad.json): aspect ratio and duration."""
    issues = []
    ratios = spec.get("aspect_ratios") or []
    if ratios and info.get("ratio") not in ratios:
        issues.append(f"aspect ratio {info.get('ratio')} is not in the plan {ratios}")
    planned = spec.get("duration_s")
    if planned and abs(info["duration"] - planned) > max(1.0, planned * 0.1):
        issues.append(f"duration {info['duration']}s differs from the plan {planned}s")
    if info.get("fps") and info["fps"] < 23.9:
        issues.append(f"frame rate {info['fps']} is below 24")
    short_side = min(info.get("width", 0), info.get("height", 0))
    if short_side and short_side < 1080:
        issues.append(f"resolution {info['width']}x{info['height']} is below 1080 on the short side")
    return issues


def cmd_all(file: Path, spec_path: Path = None, platform: str = "vertical") -> int:
    info = probe(file)
    print(json.dumps(info, ensure_ascii=False))
    issues = []
    if spec_path:
        issues += check_spec(info, json.loads(spec_path.read_text(encoding="utf-8")))
    if info.get("audio"):
        level = loudness(file)
        print(json.dumps({"loudness": level}, ensure_ascii=False))
        if "error" not in level:
            if not level["loudness_ok"]:
                issues.append(f"loudness {level['integrated_lufs']} LUFS, target {LOUDNESS_TARGET} ±{LOUDNESS_TOLERANCE}")
            if not level["peak_ok"]:
                issues.append(f"true peak {level['true_peak_dbtp']} dBTP, max {TRUE_PEAK_MAX}")
    elif is_video(info):
        issues.append("no audio track")
    if is_video(info):
        print(f"contact sheet: {cmd_sheet(file)}")
        for moment in (0.5, info["duration"] / 2, max(info["duration"] - 1.0, 0.1)):
            print(f"safe zones: {cmd_zones(file, platform, round(moment, 1))}")
        hook = [t for t in (0.0, 1.0, 2.0, 3.0) if t < info["duration"]]
        for frame in cmd_frames(file, hook):
            print(f"hook frame: {frame}")
    print("issues: none" if not issues else "issues:\n- " + "\n- ".join(issues))
    return 1 if issues else 0


def main():
    parser = argparse.ArgumentParser(description="Technical QC for ad media")
    parser.add_argument("command", choices=["info", "loudness", "sheet", "frames", "zones", "all"])
    parser.add_argument("file", type=Path)
    parser.add_argument("--count", type=int, default=12)
    parser.add_argument("--cols", type=int, default=4)
    parser.add_argument("--times", default="")
    parser.add_argument("--time", type=float)
    parser.add_argument("--platform", choices=sorted(SAFE_ZONES), default="vertical")
    parser.add_argument("--spec", type=Path)
    args = parser.parse_args()
    need_ffmpeg()
    if not args.file.exists():
        sys.exit(f"no such file: {args.file}")
    if args.command == "info":
        print(json.dumps(probe(args.file), ensure_ascii=False, indent=2))
    elif args.command == "loudness":
        print(json.dumps(loudness(args.file), ensure_ascii=False, indent=2))
    elif args.command == "sheet":
        print(cmd_sheet(args.file, args.count, args.cols))
    elif args.command == "frames":
        times = [float(t) for t in args.times.split(",") if t.strip()]
        if not times:
            sys.exit("pass --times like 0.5,1,2")
        for frame in cmd_frames(args.file, times):
            print(frame)
    elif args.command == "zones":
        print(cmd_zones(args.file, args.platform, args.time))
    else:
        sys.exit(cmd_all(args.file, args.spec, args.platform))


if __name__ == "__main__":
    main()
