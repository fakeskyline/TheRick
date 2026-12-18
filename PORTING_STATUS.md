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

**Decompilation completed:** GitHub Actions run 50389086566 successfully ran ILSpy against Assembly-CSharp.dll. The recovery artifact `therick-recovery-3` contains 37 decompiled C# files, including PlayerMove2D.cs, Enemy.cs, EnemyGen.cs, Boss1.cs, Boss2.cs, FinalBoss.cs, SceneControl.cs, Training.cs, and the supporting UI/audio scripts. The decompiled source is available in the Actions artifact; it has not been copied into the public repository.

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
- [x] Decompile Assembly-CSharp.dll with ILSpy (37 C# files in recovery artifact)
- [x] Reconstruct an editable Unity project with AssetRipper 2.0.0
- [x] Export 7 scenes, 31 prefabs, 37 script files, and 2,073 Assets files
- [x] Restore the missing Unity UI (uGUI) package dependency (com.unity.ugui 1.0.0)
- [x] Run structural project audit: all seven build scenes resolve, metadata GUIDs are unique, and custom script references resolve
- [ ] Open the reconstructed project in Unity 2020.3.17f1 and validate import/scene references
- [ ] Configure Android Build Support and build a test APK
- [ ] Add and test mobile touch controls

## Tooling and documentation

- `tools/extract_unity.py`: exports supported textures, sprites, audio, fonts, text assets, and readable serialized-object typetrees; writes inventory, summary, and failure reports.
- `docs/RECOVERY.md`: AssetRipper-first recovery workflow, UnityPy secondary extraction, managed assembly inspection, and Android validation sequence.
- `docs/ARCHIVE_INVENTORY.md`: measured archive size, scene sizes, resource stream sizes, and file counts.
- `docs/MANAGED_CODE_MAP.md`: symbol-level map of gameplay classes, player states, enemy/boss behaviors, scene/UI flow, and evidence limitations.

## Current blocker

Asset extraction, ILSpy decompilation, AssetRipper project reconstruction, and the structural audit have completed on GitHub Actions. The latest prepared project is packaged as `therick-unity-reconstruction-6`; the decompiled C# source is in `therick-recovery-3`. The audit found and fixed a missing uGUI dependency. No APK has been built yet. The next stage is to open/import the recovered project with Unity 2020.3.17f1, inspect import warnings and scene references, then configure the matching Android Build Support module and produce a test APK. Unity Editor licensing and Android module availability must be verified in CI before choosing the final build workflow.

## Technical baseline

Use **Unity 2020.3.17f1** as the first reconstruction baseline to match the player build. Do not upgrade Unity until the recovered project opens and runs reliably. Android build support must be installed for that editor version where available.
