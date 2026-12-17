# TheRick — Android porting status

## Archive inspection

The supplied Rick&Morty V.01.zip is a **Windows Unity player build**, not an editable Unity project.

- Unity version string: **2020.3.17f1** (present in player metadata and managed assembly).
- Rick and Morty.exe and UnityPlayer.dll: Windows player binaries.
- Rick and Morty_Data/Managed/Assembly-CSharp.dll: 45 KB compiled gameplay assembly.
- Rick and Morty_Data/level0 through level6: seven serialized scene files are present.
- sharedassets0.assets through sharedassets6.assets, .resS, and .resource files: serialized Unity assets and large external resource streams.
- MonoBleedingEdge/: Windows Mono runtime.

The managed assembly metadata exposes gameplay types and references including PlayerMove2D, Collision2D, SpecialBullet_AI, Boss1, Boss2, finalBoss, Enemy, PowerUp, pauseMenuSc, trainingSc, enemyGenSc, and leverSc. This suggests a 2D action/platform-style game with multiple boss encounters; this is an inference from assembly metadata, not a verified gameplay walkthrough.

## Recovery assessment

**A direct APK build is not possible from the archive as-is.** It contains Windows-native player binaries, not the Unity Editor project layout (Assets/, Packages/, ProjectSettings/). Renaming or wrapping the EXE/DLLs/data directory does not produce an Android build.

However, the archive contains more than just the EXE: it includes serialized scene files, asset databases, external resource streams, and the compiled C# gameplay assembly. These are useful reconstruction inputs. A recovery attempt can:

1. Parse the Unity serialized files and extract recoverable assets (textures, sprites, audio, fonts, animation/controller data, etc.).
2. Inspect/decompile Assembly-CSharp.dll to recover gameplay class structure and behavior where possible.
3. Recreate a Unity 2020.3.17f1 project, then rebuild scenes, object hierarchies, references, materials, animations, and settings.
4. Reimplement or adapt scripts and replace Windows-only dependencies.
5. Build an Android APK, test launch, then add touch controls in a later milestone.

This is **reconstruction**, not a guaranteed one-click conversion. Some scene/object references and project-only settings may be missing or difficult to recover; exact parity cannot be promised before extraction and validation. The original game assets/code should not be redistributed in this repository unless the rights holder permits it. Keep the repository focused on original porting tools, documentation, and independently written code until redistribution rights are clear.

## Current status

- [x] Identify engine and exact Unity version
- [x] Confirm Windows player build, not source project
- [x] Confirm seven serialized scene files and multiple serialized asset/resource files exist
- [x] Identify gameplay-related managed assembly metadata
- [x] Inspect archive file inventory and record exact scene/resource-stream sizes
- [x] Add UnityPy extraction/inventory tool and recovery documentation
- [ ] Run full serialized asset extraction (requires UnityPy in an environment with dependencies installed)
- [ ] Decompile and recover gameplay logic from managed assembly
- [ ] Reconstruct Unity project and validate scenes
- [ ] Build and test Android APK
- [ ] Add mobile touch controls (later milestone)

## Tooling added

- `tools/extract_unity.py`: exports supported textures, sprites, audio, fonts, text assets, and readable serialized-object typetrees; writes inventory, summary, and failure reports.
- `docs/RECOVERY.md`: AssetRipper-first recovery workflow, UnityPy secondary extraction, managed assembly inspection, and Android validation sequence.
- `docs/ARCHIVE_INVENTORY.md`: measured archive size, scene sizes, resource stream sizes, and file counts.

The extraction script has been committed but has not yet been run against the archive: this execution environment has no network access to install UnityPy. No extracted assets, reconstructed Unity project, or APK are being claimed at this stage.

## Technical baseline

Use **Unity 2020.3.17f1** as the first reconstruction baseline to match the player build. Do not upgrade Unity until the recovered project opens and runs reliably. Android build support must be installed for that exact editor version where available.
