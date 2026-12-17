# Verified archive inventory

Source: the user-supplied Rick&Morty V.01.zip archive, inspected directly.

- Archive entries: 172
- Total expanded size: 711,266,043 bytes (about 678.3 MiB)
- Main player: Rick and Morty.exe (653,824 bytes)
- Native player library: UnityPlayer.dll (28,103,768 bytes)
- Managed gameplay assembly: Rick and Morty_Data/Managed/Assembly-CSharp.dll (45,056 bytes)
- Unity version: 2020.3.17f1
- Scene files: level0 through level6 (7 files; total 108,816 bytes)
- Shared serialized asset databases: sharedassets0.assets through sharedassets6.assets (7 files)
- External resource streams: six .resS files and five .resource files
- Unity global metadata: globalgamemanagers and globalgamemanagers.assets
- Script assembly registry: ScriptingAssemblies.json
- Managed directory: 104 DLL files in the archive

## Largest external resource streams

| File | Size |
|---|---:|
| sharedassets5.assets.resS | 333,211,412 bytes |
| sharedassets4.assets.resS | 157,845,188 bytes |
| sharedassets3.assets.resS | 131,287,384 bytes |
| sharedassets6.assets.resS | 6,621,120 bytes |
| sharedassets2.assets.resS | 5,573,180 bytes |
| sharedassets0.assets.resS | 3,417,552 bytes |

The resource streams account for most of the archive's expanded size. They are not disposable cache files: they are external data referenced by Unity serialized asset files and must be preserved during extraction.

## Scene file sizes

| File | Size |
|---|---:|
| level0 | 5,656 bytes |
| level1 | 6,496 bytes |
| level2 | 9,688 bytes |
| level3 | 21,504 bytes |
| level4 | 22,840 bytes |
| level5 | 24,048 bytes |
| level6 | 7,584 bytes |

Small scene-file sizes do not imply empty scenes: scene files hold serialized object data and reference other assets/resources stored in the shared asset files.

## Interpretation

The archive contains the core serialized inputs needed for a serious recovery attempt. The large .resS streams should be processed together with their matching sharedassets*.assets files and the complete game data directory. Extracting only the seven level files would lose dependencies.

## Scene-level evidence recovered from serialized strings

The seven scene files were read directly from the archive and their printable strings inspected. These are object/UI labels embedded in the serialized data, not a full hierarchy reconstruction.

- level0: Main Camera, Disclaimer.
- level1: Level Controller, Canvas, Main Camera, EventSystem, Menu, disclaimer text, and input labels.
- level2: Play, Black Box, support, training Btn, Dialogue, Training.
- level3: Training-oriented scene labels including Player, Lever, Level, Shoot Stand End, Hit End, Shoot Crouch End, Power Up Screen, Training Sc, enemy Pos, health/points labels, and keyboard input labels.
- level4: Main gameplay scene labels including Rick, Morty, Game Manager, Scene Control, Pause Menu, Sound Manager, ground, BG 1/BG 2, and dialogue strings.
- level5: Boss encounter scene labels including Final Boss Pos, Boss 2 Gen, Boss 2 Attack Pos, Boss1 Pos Gen, Enemy Gen, Player, Game Manager, health/energy UI, and Retry.
- level6: retry/menu scene labels including retry 1, Exit 1, Main Camera, and Menu.

This gives a more concrete scene map than filenames alone: level1 appears to be the main menu, level2 a play/training selection screen, level3 a training scene, level4 a primary gameplay scene, level5 a boss scene, and level6 a retry/menu flow. Those scene roles are inferred from embedded labels and still need validation in an exported project or running game.
