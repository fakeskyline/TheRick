# TheRick — Android porting status

## Archive inspection

The supplied Rick&Morty V.01.zip is a **Windows Unity player build**, not an editable Unity project.

- Unity version: **2020.3.17f1**.
- Rick and Morty.exe and UnityPlayer.dll: Windows player binaries.
- Rick and Morty_Data/Managed/Assembly-CSharp.dll: 45 KB compiled gameplay assembly.
- Rick and Morty_Data/level0 through level6: seven serialized scene files.
- sharedassets0.assets through sharedassets6.assets, .resS, and .resource files: serialized Unity assets and large external resource streams.
- MonoBleedingEdge/: Windows Mono runtime.

The ZIP archive has now been fully extracted in the working environment. The extracted game data occupies approximately 678.3 MiB. The RAR archive has not been used in this stage.

## Managed-code inspection

The compiled Assembly-CSharp.dll was scanned for printable identifiers. The resulting class/behavior map is documented in [docs/MANAGED_CODE_MAP.md](docs/MANAGED_CODE_MAP.md).

Confirmed identifiers include PlayerMove2D, Collision2D, Boss1, Boss2, FinalBoss, Enemy, EnemyGen, EnemyCount, EnemyBullet, PlayerBullet, SpecialBullet_AI, LevelLoader, SceneControl, PauseMenu, SoundManager, Training, Lever, and related components. Coroutine/state-machine names expose player shooting, hit, hurt, reload, and special-action flows, as well as boss attack phases.

**Important limitation:** this is symbol/string inspection, not C# decompilation. Method bodies, exact formulas, control mappings, serialized values, and complete state transitions have not been recovered.

## Recovery assessment

**A direct APK build is not possible from the archive as-is.** It contains Windows-native player binaries, not the Unity Editor project layout (Assets/, Packages/, ProjectSettings/). Renaming or wrapping the EXE/DLLs/data directory does not produce an Android build.

The archive does contain useful reconstruction inputs: serialized scene files, asset databases, external resource streams, and the compiled gameplay assembly. A recovery attempt can:

1. Parse the Unity serialized files and export recoverable assets (textures, sprites, audio, fonts, animation/controller data, etc.).
2. Decompile Assembly-CSharp.dll to recover gameplay logic where possible.
3. Recreate a Unity 2020.3.17f1 project, then rebuild scenes, object hierarchies, references, materials, animations, and settings.
4. Reimplement or adapt scripts and replace Windows-only dependencies.
5. Build an Android APK and validate it on a device; touch controls are a required mobile adaptation.

This is reconstruction, not guaranteed one-click conversion. Some scene/object references and project-only settings may be missing or difficult to recover; exact parity cannot be promised before extraction and validation. The original game assets/code should not be redistributed in this repository unless the rights holder permits it. Keep the repository focused on original porting tools, documentation, and independently written code until redistribution rights are clear.

## Current status

- [x] Identify engine and exact Unity version
- [x] Confirm Windows player build, not source project
- [x] Fully extract the supplied ZIP archive into the working environment
- [x] Confirm seven serialized scene files and multiple serialized asset/resource files exist
- [x] Inspect scene labels and record likely scene roles (inferences are marked as such)
- [x] Inspect managed assembly identifiers and document gameplay component map
- [x] Add UnityPy extraction/inventory tool and recovery documentation
- [ ] Run full serialized asset extraction (UnityPy is not installed in this environment)
- [ ] Decompile and recover gameplay logic from managed assembly
- [ ] Reconstruct Unity project and validate scenes
- [ ] Build and test Android APK
- [ ] Add mobile touch controls

## Tooling and documentation

- `tools/extract_unity.py`: exports supported textures, sprites, audio, fonts, text assets, and readable serialized-object typetrees; writes inventory, summary, and failure reports.
- `docs/RECOVERY.md`: AssetRipper-first recovery workflow, UnityPy secondary extraction, managed assembly inspection, and Android validation sequence.
- `docs/ARCHIVE_INVENTORY.md`: measured archive size, scene sizes, resource stream sizes, and file counts.
- `docs/MANAGED_CODE_MAP.md`: symbol-level map of gameplay classes, player states, enemy/boss behaviors, scene/UI flow, and evidence limitations.

## Current blocker

The next high-value step is to run AssetRipper or UnityPy against the extracted game data and decompile Assembly-CSharp.dll with ILSpy. The environment currently lacks UnityPy, .NET/ILSpy, and AssetRipper; its package installation attempt failed because DNS/network access is unavailable. No extracted Unity project, decompiled source, or APK is being claimed.

## Technical baseline

Use **Unity 2020.3.17f1** as the first reconstruction baseline to match the player build. Do not upgrade Unity until the recovered project opens and runs reliably. Android build support must be installed for that editor version where available.
