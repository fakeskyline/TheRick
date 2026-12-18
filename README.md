# TheRick — Android port

This repository tracks reconstruction of Rick and Morty The Game for Android from a supplied Windows Unity player build.

The archive is not an editable Unity project. It contains a Windows player, seven serialized scene files, shared asset databases/resource streams, and a compiled managed gameplay assembly. The initial engine baseline is Unity 2020.3.17f1.

## Recovery

Start with docs/RECOVERY.md. The measured archive contents and scene labels are in docs/ARCHIVE_INVENTORY.md; gameplay symbols from Assembly-CSharp.dll are mapped in docs/MANAGED_CODE_MAP.md; preliminary names found in serialized asset files are recorded in docs/SERIALIZED_ASSET_CLUES.md.

The preferred next pass is to export an editable project with AssetRipper, then use the included UnityPy script to inventory serialized objects and extract supported assets.

```bash
python -m pip install -r requirements.txt
python tools/extract_unity.py "/path/to/Rick and Morty_Data" --output recovered --dump-typetrees
```

The extraction output is local working material and should not be committed to this public repository unless redistribution rights are confirmed.

## Status

See PORTING_STATUS.md for verified archive findings, completed inspection steps and current blockers.

## Important

This is a reconstruction project, not a direct EXE-to-APK conversion. A working Android build requires recovered scenes/assets, repaired gameplay scripts, and a Unity Editor installation with Android Build Support. No APK is claimed until it has actually been built and tested.
