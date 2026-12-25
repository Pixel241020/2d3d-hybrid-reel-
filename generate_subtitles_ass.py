#!/usr/bin/env python3
"""Generate styled .ass subtitles matching the hybrid 2D-on-3D Reel style.

Default styling is calibrated for a 1080x1920 (9:16) vertical canvas:
- Bold geometric sans-serif (default: Montserrat ExtraBold)
- Pure white fill (#FFFFFF)
- Thick black outline (~8px) + subtle dark drop shadow
- Centered horizontally at ~73% vertical height (safe above Instagram bottom UI)
- Supports either pre-chunked beats [{"start": 0.0, "end": 0.5, "text": "..."}]
  or auto-chunking longer phrases into 1-2 word beats with --chunk-words 2.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def format_ass_time(seconds: float) -> str:
    if seconds < 0:
        seconds = 0.0
    total_cs = int(round(seconds * 100))
    hours, rem = divmod(total_cs, 360000)
    minutes, rem = divmod(rem, 6000)
    secs, cs = divmod(rem, 100)
    return f"{hours}:{minutes:02d}:{secs:02d}.{cs:02d}"


def escape_ass_text(text: str) -> str:
    return text.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}").strip()


def split_into_beats(entries: list[dict[str, Any]], max_words: int | None) -> list[dict[str, Any]]:
    if not max_words or max_words <= 0:
        return entries
    beats: list[dict[str, Any]] = []
    for entry in entries:
        text = str(entry["text"]).strip()
        words = text.split()
        start = float(entry["start"])
        end = float(entry["end"])
        if len(words) <= max_words or end <= start:
            beats.append({"start": start, "end": end, "text": text})
            continue
        groups = [words[i : i + max_words] for i in range(0, len(words), max_words)]
        step = (end - start) / len(groups)
        for idx, grp in enumerate(groups):
            g_start = start + idx * step
            g_end = start + (idx + 1) * step
            beats.append({"start": g_start, "end": g_end, "text": " ".join(grp)})
    return beats


def build_ass(
    entries: list[dict[str, Any]],
    width: int = 1080,
    height: int = 1920,
    font: str = "Montserrat ExtraBold",
    font_size: int = 86,
    outline: float = 8.0,
    shadow: float = 4.0,
    margin_v: int = 515,
    title_text: str | None = None,
    title_duration: float = 2.0,
) -> str:
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: ReelSub,{font},{font_size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,-1,0,0,0,100,100,0,0,1,{outline},{shadow},2,60,60,{margin_v},1
Style: TitleCard,{font},{int(font_size * 1.45)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,6,0,1,{outline * 0.5},{shadow * 1.2},5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header.rstrip("\n")]
    if title_text:
        cx = width // 2
        cy = int(height * 0.57)
        t_end = format_ass_time(title_duration)
        lines.append(
            f"Dialogue: 1,0:00:00.00,{t_end},TitleCard,,0,0,0,,{{\\pos({cx},{cy})}}{escape_ass_text(title_text.upper())}"
        )

    for item in entries:
        start = format_ass_time(float(item["start"]))
        end = format_ass_time(float(item["end"]))
        text = escape_ass_text(str(item["text"]))
        if not text:
            continue
        lines.append(f"Dialogue: 0,{start},{end},ReelSub,,0,0,0,,{text}")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate lower-third 1-2 word Reel .ass subtitles.")
    parser.add_argument("input_json", type=Path, help="Path to JSON list of {start, end, text} items.")
    parser.add_argument("output_ass", type=Path, help="Destination .ass file path.")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--font", type=str, default="Montserrat ExtraBold")
    parser.add_argument("--font-size", type=int, default=86)
    parser.add_argument("--outline", type=float, default=8.0)
    parser.add_argument("--shadow", type=float, default=4.0)
    parser.add_argument("--margin-v", type=int, default=515, help="Bottom margin (~73% from top at 1920px height).")
    parser.add_argument("--chunk-words", type=int, default=2, help="Auto-split entries longer than N words (0 disables).")
    parser.add_argument("--title", type=str, default=None, help="Optional uppercase opening title card text.")
    parser.add_argument("--title-duration", type=float, default=2.0, help="Duration of title card in seconds.")
    args = parser.parse_args()

    raw_data = json.loads(args.input_json.read_text(encoding="utf-8"))
    if not isinstance(raw_data, list):
        raise ValueError("Input JSON must be a list of {start, end, text} objects.")

    beats = split_into_beats(raw_data, args.chunk_words)
    ass_content = build_ass(
        beats,
        width=args.width,
        height=args.height,
        font=args.font,
        font_size=args.font_size,
        outline=args.outline,
        shadow=args.shadow,
        margin_v=args.margin_v,
        title_text=args.title,
        title_duration=args.title_duration,
    )
    args.output_ass.parent.mkdir(parents=True, exist_ok=True)
    args.output_ass.write_text(ass_content, encoding="utf-8")
    print(f"Wrote {len(beats)} subtitle beats to {args.output_ass}")


if __name__ == "__main__":
    main()
