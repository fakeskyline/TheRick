#!/usr/bin/env python3
"""Inventory Unity player data for a reconstruction project.

Usage:
  python tools/inventory_unity.py "/path/to/Rick and Morty_Data" --out inventory.json

This reports serialized object metadata only; it does not redistribute/extract assets.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import UnityPy
except ImportError:
    raise SystemExit(
        "UnityPy is required. Install dependencies with: "
        "python -m pip install -r requirements.txt"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path, help="Path to the game's *_Data directory")
    parser.add_argument("--out", type=Path, default=Path("unity-inventory.json"))
    args = parser.parse_args()

    if not args.data_dir.is_dir():
        parser.error(f"Not a directory: {args.data_dir}")

    env = UnityPy.load(str(args.data_dir))
    rows = []
    for obj in env.objects:
        try:
            data = obj.read()
            name = getattr(data, "name", "") or ""
        except Exception as exc:  # Keep inventory going if one object is malformed.
            name = ""
            error = f"{type(exc).__name__}: {exc}"
        else:
            error = None

        rows.append({
            "source": str(getattr(obj.assets_file, "name", "")),
            "path_id": int(obj.path_id),
            "type": str(obj.type.name),
            "name": name,
            "byte_size": int(getattr(obj, "byte_size", 0)),
            "error": error,
        })

    result = {
        "input": str(args.data_dir),
        "object_count": len(rows),
        "objects": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Indexed {len(rows)} serialized objects -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
