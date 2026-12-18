# TheRick — recovery and Godot port

This repository contains two independent tracks:

- **Unity recovery:** the reconstructed Unity 2020.3.17f1 project is published in [Release v0.2](https://github.com/fakeskyline/TheRick/releases/tag/v0.2) as `therick-unity-project.zip`.
- **Godot port:** the new native Godot project is under [`godot/`](godot/) on the `godot-port` branch. It is being rebuilt independently; the Unity project and its reconstruction workflow remain preserved.

## Godot port

The initial scaffold includes a main menu, a basic 2D movement prototype, touch controls, and a CI workflow that imports supported assets from the v0.2 Unity archive and attempts an Android debug export.

See [`godot/README.md`](godot/README.md) for implementation details and [`PORTING_STATUS.md`](PORTING_STATUS.md) for verified progress.

## Unity recovery documentation

- [Recovery process](docs/RECOVERY.md)
- [Archive inventory](docs/ARCHIVE_INVENTORY.md)
- [Managed code map](docs/MANAGED_CODE_MAP.md)
- [Serialized asset clues](docs/SERIALIZED_ASSET_CLUES.md)

## Build

The Godot CI workflow is [Godot Android port](.github/workflows/godot-port.yml). It uses Godot headlessly on GitHub Actions; no local Godot Editor or Unity license is required.

The current Godot project is an early prototype. No finished Android port is claimed until the APK is built and tested on a device.
