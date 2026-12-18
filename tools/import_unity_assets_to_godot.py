#!/usr/bin/env python3
"""Inventory a recovered Unity project and copy Godot-readable source assets.

This is intentionally a conservative first-pass importer: it does not pretend
that Unity scenes, prefabs, materials, shaders, or C# scripts are converted.
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

COPY_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tga",
    ".wav", ".ogg", ".mp3", ".flac",
    ".ttf", ".otf",
    ".obj", ".gltf", ".glb", ".dae",
}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--unity-root", required=True, type=Path)
    parser.add_argument("--godot-root", required=True, type=Path)
    args = parser.parse_args()

    unity = args.unity_root.resolve()
    godot = args.godot_root.resolve()
    assets = unity / "Assets"
    if not assets.is_dir():
        raise SystemExit(f"Unity Assets directory not found under {unity}")

    destination = godot / "assets" / "recovered"
    copied: list[str] = []
    scenes: list[str] = []
    prefabs: list[str] = []
    scripts: list[str] = []
    unsupported: dict[str, int] = {}

    for source in assets.rglob("*"):
        if not source.is_file() or source.suffix.lower() == ".meta":
            continue
        relative = source.relative_to(assets).as_posix()
        suffix = source.suffix.lower()
        if suffix == ".unity":
            scenes.append(relative)
        elif suffix == ".prefab":
            prefabs.append(relative)
        elif suffix == ".cs":
            scripts.append(relative)
        if suffix in COPY_EXTENSIONS:
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            copied.append((Path("assets/recovered") / relative).as_posix())
        else:
            unsupported[suffix or "[no extension]"] = unsupported.get(suffix or "[no extension]", 0) + 1

    manifest = {
        "source_project": str(unity),
        "unity_version": (unity / "ProjectSettings/ProjectVersion.txt").read_text(errors="replace").strip()
            if (unity / "ProjectSettings/ProjectVersion.txt").exists() else "unknown",
        "copied_assets": copied,
        "unity_scenes": sorted(scenes),
        "unity_prefabs": sorted(prefabs),
        "unity_scripts": sorted(scripts),
        "unsupported_file_extensions": unsupported,
        "notes": [
            "Textures, audio, fonts, and common model formats are copied without conversion.",
            "Unity .unity scenes and .prefab files require manual scene reconstruction.",
            "Unity C# scripts are inventoried, not mechanically translated to GDScript.",
            "Unity materials, shaders, animation controllers, and serialized references need dedicated conversion."
        ],
    }
    output = godot / "recovery_manifest.json"
    output.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Copied {len(copied)} assets")
    print(f"Found {len(scenes)} Unity scenes, {len(prefabs)} prefabs, {len(scripts)} C# scripts")
    print(f"Wrote {output}")

if __name__ == "__main__":
    main()
