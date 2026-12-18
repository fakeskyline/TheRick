#!/usr/bin/env python3
"""Prepare and audit an AssetRipper-exported Unity project."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("usage: prepare_unity_project.py <unity-project-root>")

root = Path(sys.argv[1]).resolve()
assets = root / "Assets"
settings = root / "ProjectSettings"
manifest_path = root / "Packages" / "manifest.json"
required = [assets, settings, manifest_path]
missing = [str(p) for p in required if not p.exists()]
if missing:
    raise SystemExit("Missing Unity project paths: " + ", ".join(missing))

manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
deps = manifest.setdefault("dependencies", {})
# Unity 2020.3's built-in uGUI package provides the UI component GUIDs
# serialized throughout the recovered scenes.
deps["com.unity.ugui"] = "1.0.0"
manifest["dependencies"] = dict(sorted(deps.items()))
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

version_file = settings / "ProjectVersion.txt"
version = version_file.read_text(encoding="utf-8").strip()
if "2020.3.17f1" not in version:
    raise SystemExit(f"Unexpected Unity editor version: {version}")

# Build-settings scene references must resolve to actual scene files.
build_settings = (settings / "EditorBuildSettings.asset").read_text(encoding="utf-8")
scene_paths = re.findall(r"^\\s*path: (.+\\.unity)$", build_settings, re.M)
missing_scenes = [p for p in scene_paths if not (root / p).is_file()]
if not scene_paths or missing_scenes:
    raise SystemExit(f"Invalid build scenes. Listed={scene_paths}; missing={missing_scenes}")

# Verify metadata GUID uniqueness and serialized script references.
guid_to_meta = {}
duplicate_guids = []
for meta in root.rglob("*.meta"):
    match = re.search(r"^guid: ([0-9a-f]{32})$", meta.read_text(encoding="utf-8", errors="ignore"), re.M)
    if not match:
        continue
    guid = match.group(1)
    if guid in guid_to_meta:
        duplicate_guids.append((guid, str(guid_to_meta[guid].relative_to(root)), str(meta.relative_to(root))))
    guid_to_meta[guid] = meta

script_guids = {
    re.search(r"^guid: ([0-9a-f]{32})$", p.read_text(encoding="utf-8", errors="ignore"), re.M).group(1)
    for p in root.rglob("*.cs.meta")
    if re.search(r"^guid: ([0-9a-f]{32})$", p.read_text(encoding="utf-8", errors="ignore"), re.M)
}
script_refs = Counter()
for source in list(assets.rglob("*.unity")) + list(assets.rglob("*.prefab")):
    text = source.read_text(encoding="utf-8", errors="ignore")
    script_refs.update(re.findall(r"m_Script: \\{fileID: -?\\d+, guid: ([0-9a-f]{32})", text))

builtin_guids = {
    "0000000000000000e000000000000000",
    "0000000000000000f000000000000000",
}
ugui_guid = "d3e719b59ab71ba3f6b398058c866280"
unresolved = {
    guid: count for guid, count in script_refs.items()
    if guid not in script_guids and guid not in builtin_guids and guid != ugui_guid
}
if duplicate_guids or unresolved:
    raise SystemExit(
        f"Project metadata audit failed. Duplicate GUIDs={duplicate_guids[:10]}; "
        f"unresolved script GUIDs={unresolved}"
    )

scenes = sorted(assets.rglob("*.unity"))
prefabs = sorted(assets.rglob("*.prefab"))
scripts = sorted(assets.rglob("*.cs"))
report = [
    "# Reconstructed Unity project audit",
    "",
    f"- Unity Editor: {version}",
    f"- uGUI package: {deps['com.unity.ugui']}",
    f"- Build-settings scenes: {len(scene_paths)}",
    f"- Scene files: {len(scenes)}",
    f"- Prefabs: {len(prefabs)}",
    f"- C# scripts: {len(scripts)}",
    f"- Metadata GUIDs: {len(guid_to_meta)} (no duplicates)",
    f"- Serialized script references: {sum(script_refs.values())}",
    f"- Unresolved custom script references: {len(unresolved)}",
    "",
    "## Build scenes",
    *[f"- {p}" for p in scene_paths],
    "",
    "## Result",
    "Structural audit passed. Unity Editor import and Android compilation still require the matching licensed Unity Editor with Android Build Support.",
]
(root / "PORT_VALIDATION.md").write_text("\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
