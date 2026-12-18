# TheRick — porting status

## Unity recovery — preserved

The recovered Unity project remains available in GitHub Release [v0.2 — Godot Port](https://github.com/fakeskyline/TheRick/releases/tag/v0.2) as `therick-unity-project.zip`.

Verified reconstruction baseline:
- Unity 2020.3.17f1.
- 7 scenes, 31 prefabs, 37 C# scripts.
- 2,073 files under Assets.
- Reconstructed project passed structural checks for scene paths, unique metadata GUIDs, and custom script references.

The legacy Unity Android workflow remains in the repository as a separate path. It requires a Unity license secret and is not used by the Godot port.

## Godot port — active

The independent Godot project lives under `godot/` on branch `godot-port`. Unity reconstruction files and workflows are not overwritten.

Implemented:
- Godot 4.4.1 project scaffold.
- Main menu and transition to a prototype level.
- Basic 2D player movement and jump.
- On-screen touch controls.
- Asset inventory/copy script for common image, audio, font, and model formats.
- GitHub Actions workflow that downloads the Unity project from Release v0.2, imports supported assets, validates Godot headlessly, and attempts an Android debug APK export.

Not yet verified:
- First Godot Actions run.
- Android export and APK installation.
- Conversion of Unity scenes, prefabs, materials, animation controllers, physics settings, and gameplay scripts.

## Next work

1. Run and repair the Godot CI workflow from its logs.
2. Review the generated recovery manifest and copied assets.
3. Rebuild the original Unity scenes in Godot, beginning with the first playable level.
4. Port player behavior, enemies, bosses, UI, animation, audio, and progression.
5. Test the APK on a physical Android device.

The current Godot build is an early prototype, not a completed port.
