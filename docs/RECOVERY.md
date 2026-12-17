# Recovering TheRick from the Windows player build

The supplied archive is a Unity **player build**, not an editable Editor project. The goal is to recover as much serialized project data as possible, then repair and validate it in the matching Unity Editor.

## 1. Keep the source build intact

Extract the archive to a local folder. The input to the extraction tools is the complete game data directory, Rick and Morty_Data, not just one .assets file. Keep the original archive and extracted game private. This repository contains recovery tooling, not the game's original copyrighted assets.

## 2. Preferred recovery: AssetRipper

AssetRipper is designed to read Unity serialized files and export an editable Unity project. Its upstream project documents support across Unity versions from 3.5 onward, while noting that support quality varies by version.

1. Download AssetRipper from its official project page: https://assetripper.com/download.html
2. Launch it and load the complete extracted game folder (the folder containing Rick and Morty.exe and Rick and Morty_Data).
3. Wait for loading and dependency processing to finish.
4. Use Export / Export Unity Project and select a new empty output folder.
5. Keep the export log. If export reports failures, retain the log and partial project output; partial recovery is still useful.

The upstream AssetRipper GUI export is the baseline workflow. Do not assume that third-party CLI wrappers are official AssetRipper features.

## 3. Secondary extraction and inventory with UnityPy

Python 3.10+ is recommended. Install the dependency:

    python -m pip install -r requirements.txt

Run from the repository root:

    python tools/extract_unity.py "/path/to/Rick and Morty_Data" --output recovered --dump-typetrees

The tool writes:
- inventory.json: serialized object names, types, path IDs and source asset files.
- summary.json: counts by Unity object type and export totals.
- Textures/, Sprites/, Audio/, Fonts/, TextAssets/: supported standalone assets.
- SerializedObjects/: JSON typetrees for readable scene objects and, with --dump-typetrees, other objects.
- failures.json: objects that could not be decoded/exported.

UnityPy is a useful secondary inspection/export tool. It is not a replacement for AssetRipper's project reconstruction.

## 4. Recover scripts

The player contains Rick and Morty_Data/Managed/Assembly-CSharp.dll. It is compiled C# code, not source .cs files. Inspect it with a .NET assembly decompiler such as ILSpy or dnSpyEx in a desktop environment. Export the decompiled source for analysis, but expect to repair namespaces, references, and Unity API compatibility manually.

The assembly metadata previously exposed names such as PlayerMove2D, Collision2D, Enemy, PowerUp, Boss1, Boss2, finalBoss, pauseMenuSc, trainingSc, enemyGenSc, and leverSc. These names are leads, not proof that every class can be restored exactly.

## 5. Rebuild and validate

Use Unity **2020.3.17f1** as the first Editor baseline. Open the AssetRipper export in that Editor version if possible. Resolve missing scripts and references before changing engine versions.

Validation order:
1. Project opens without import errors.
2. Each recovered scene opens and its hierarchy is present.
3. Textures, sprites, audio and materials resolve.
4. Script references and serialized fields are repaired.
5. Player movement, collisions, enemies, UI, scene transitions and boss logic are tested.
6. Android Build Support is installed for the same Editor version.
7. Build a test APK and verify launch before implementing touch controls.

A Windows player build cannot be converted directly into an Android APK: its EXE and native player libraries target Windows. The scenes, assets and managed assembly must be recovered and rebuilt for Android.

## 6. What cannot be promised

A player build does not contain every original Editor setting, source asset, package manifest, or original C# source file. Some serialized data may be stripped, unavailable, or difficult to reconstruct. AssetRipper can produce a strong starting project, but it does not guarantee a working, identical game. Exact gameplay restoration requires inspecting exported scenes and decompiled gameplay logic, then testing the result in Unity.

## References

- AssetRipper project and supported Unity version range: https://github.com/AssetRipper/AssetRipper
- AssetRipper serialized file guide: https://assetripper.com/guide/prevention/serialized-files.html
- UnityPy documentation and examples: https://github.com/K0lb3/UnityPy
