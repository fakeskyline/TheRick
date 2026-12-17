#!/usr/bin/env python3
"""Extract recoverable assets and serialized object metadata from a Unity player build."""
from __future__ import annotations
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

try:
    import UnityPy
except ImportError:
    print("UnityPy is missing. Install with: python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(2)

def safe_name(value: Any, fallback: str) -> str:
    text = str(value or fallback).strip()
    text = re.sub(r"[^\w .()\-]+", "_", text, flags=re.UNICODE)
    text = re.sub(r"\s+", " ", text).strip(" .")
    return (text[:100] or fallback)

def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

def get_typetree(obj: Any) -> Any:
    try:
        return obj.read_typetree()
    except Exception:
        try:
            return obj.parse_as_dict()
        except Exception:
            return None

def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory and extract assets from a Unity game data folder.")
    parser.add_argument("input", type=Path, help="Game_Data folder or directory containing Unity serialized files")
    parser.add_argument("--output", type=Path, default=Path("recovered"), help="Output directory")
    parser.add_argument("--dump-typetrees", action="store_true", help="Write JSON typetrees for every readable object")
    args = parser.parse_args()
    source = args.input.expanduser().resolve()
    output = args.output.expanduser().resolve()
    if not source.exists():
        parser.error(f"Input does not exist: {source}")
    output.mkdir(parents=True, exist_ok=True)
    print(f"[+] Loading Unity data: {source}")
    env = UnityPy.load(str(source))
    counts: Counter[str] = Counter()
    exported: Counter[str] = Counter()
    records: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    objects = list(env.objects.values()) if isinstance(env.objects, dict) else list(env.objects)
    total = len(objects)

    for index, obj in enumerate(objects):
        kind = getattr(getattr(obj, "type", None), "name", "Unknown")
        counts[kind] += 1
        try:
            name = obj.peek_name() or f"{kind}_{obj.path_id}"
        except Exception:
            name = f"{kind}_{obj.path_id}"
        record = {"index": index, "type": kind, "name": str(name),
                  "path_id": int(obj.path_id),
                  "assets_file": str(getattr(getattr(obj, "assets_file", None), "name", ""))}
        records.append(record)
        stem = f"{safe_name(name, kind)}_{obj.path_id}"
        try:
            if kind == "Texture2D":
                item = obj.read()
                if item.m_Width and item.m_Height:
                    dest = output / "Textures" / f"{stem}.png"
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    item.image.save(dest)
                    exported[kind] += 1
            elif kind == "Sprite":
                item = obj.read()
                dest = output / "Sprites" / f"{stem}.png"
                dest.parent.mkdir(parents=True, exist_ok=True)
                item.image.save(dest)
                exported[kind] += 1
            elif kind == "AudioClip":
                item = obj.read()
                for clip_name, payload in item.samples.items():
                    dest = output / "Audio" / f"{safe_name(clip_name, stem)}.wav"
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(payload)
                    exported[kind] += 1
            elif kind == "TextAsset":
                item = obj.read()
                dest = output / "TextAssets" / f"{stem}.txt"
                dest.parent.mkdir(parents=True, exist_ok=True)
                raw = item.m_Script
                dest.write_bytes(raw.encode("utf-8", "surrogateescape") if isinstance(raw, str) else bytes(raw))
                exported[kind] += 1
            elif kind == "Font":
                item = obj.read()
                if item.m_FontData:
                    ext = ".otf" if bytes(item.m_FontData[:4]) == b"OTTO" else ".ttf"
                    dest = output / "Fonts" / f"{stem}{ext}"
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(bytes(item.m_FontData))
                    exported[kind] += 1

            if args.dump_typetrees or kind in {"GameObject", "Transform", "RectTransform", "MonoBehaviour", "Scene"}:
                tree = get_typetree(obj)
                if tree is not None:
                    write_json(output / "SerializedObjects" / kind / f"{stem}.json", tree)
                    exported[f"{kind} JSON"] += 1
        except Exception as exc:
            failures.append({**record, "error": f"{type(exc).__name__}: {exc}"})
        if (index + 1) % 500 == 0:
            print(f"    processed {index + 1}/{total} objects")

    write_json(output / "inventory.json", records)
    write_json(output / "summary.json", {
        "input": str(source), "object_count": len(records),
        "counts_by_type": dict(counts.most_common()),
        "exported": dict(exported), "failure_count": len(failures)})
    write_json(output / "failures.json", failures)
    print("[+] Object counts:")
    for kind, count in counts.most_common():
        print(f"    {kind}: {count}")
    print("[+] Exported:")
    for kind, count in exported.most_common():
        print(f"    {kind}: {count}")
    print(f"[+] Output: {output}")
    print(f"[+] Failures: {len(failures)} (see failures.json)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
