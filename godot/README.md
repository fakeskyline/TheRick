# TheRick — Godot port

This directory contains the first native Godot implementation. It is separate from the recovered Unity project, which remains available in the `v0.2` release asset.

## Current implementation

- Godot 4.4.1 project scaffold.
- Main menu and scene transition.
- Initial 2D movement/jump prototype.
- Basic on-screen movement and jump controls.
- Asset inventory/copy pipeline in `../tools/import_unity_assets_to_godot.py`.

## Conversion status

The importer copies common image, audio, font, and model formats and inventories Unity scenes, prefabs, and C# scripts. It does **not** automatically convert Unity serialized scenes, prefabs, materials, animation controllers, physics settings, or scripts. Those are being rebuilt and ported in stages.

The Unity reconstruction is intentionally kept separate and is not modified by the Godot port.
