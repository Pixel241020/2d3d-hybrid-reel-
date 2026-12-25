#!/usr/bin/env python3
"""Download seamless 1K (or 2K) CC0 PBR texture packs from Poly Haven API.

Saves each requested asset as:
  <out_dir>/<label>/color.jpg
  <out_dir>/<label>/normal.jpg
  <out_dir>/<label>/roughness.jpg

Usage:
  python3 fetch_polyhaven_pbr.py ./textures \
    brick=red_brick asphalt=asphalt_02 concrete=concrete_floor_02 wood=wood_planks

Add --res 2k for higher-resolution packs.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

HEADERS = {"User-Agent": "Antigravity3D/1.0"}
MAP_KEYS = [
    ("Diffuse", "color.jpg"),
    ("nor_gl", "normal.jpg"),
    ("Rough", "roughness.jpg"),
]


def fetch_asset(label: str, asset_id: str, out_dir: Path, res: str) -> None:
    asset_dir = out_dir / label
    asset_dir.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(f"https://api.polyhaven.com/files/{asset_id}", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    for key, fname in MAP_KEYS:
        if key not in data:
            print(f"[warn] {label} ({asset_id}) missing channel '{key}'", file=sys.stderr)
            continue
        url = data[key][res]["jpg"]["url"]
        dest = asset_dir / fname
        dreq = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(dreq, timeout=30) as dresp:
            dest.write_bytes(dresp.read())
        print(f"Saved {label}/{fname} ({dest.stat().st_size // 1024} KB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Download CC0 PBR texture sets from Poly Haven.")
    parser.add_argument("out_dir", type=Path, help="Destination textures directory.")
    parser.add_argument(
        "assets",
        nargs="+",
        help="List of label=polyhaven_id pairs (e.g. brick=red_brick asphalt=asphalt_02).",
    )
    parser.add_argument("--res", choices=["1k", "2k"], default="1k", help="Texture resolution (default: 1k).")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for spec in args.assets:
        if "=" in spec:
            label, asset_id = spec.split("=", 1)
        else:
            label = asset_id = spec
        fetch_asset(label.strip(), asset_id.strip(), args.out_dir, args.res)


if __name__ == "__main__":
    main()
