# TheRick — Android porting status

## Source build inspection

The supplied archive is a **Windows player build**, not a Unity Editor project.

Detected Unity version: **2020.3.17f1** (from `Rick and Morty_Data/globalgamemanagers`).

Observed files include:

- `Rick and Morty.exe` — Windows player executable
- `Rick and Morty_Data/Managed/Assembly-CSharp.dll` — compiled game assembly
- `Rick and Morty_Data/Managed/UnityEngine.*.dll` — Unity managed runtime modules
- `Rick and Morty_Data/` — player data and assets
- `MonoBleedingEdge/` — Mono runtime files
- `UnityPlayer.dll` — Windows native player library

## Why an APK cannot be built from this archive as-is

Unity Android builds are produced by the Unity Editor from a project (scenes, project settings, assets, scripts and platform configuration). A Windows player folder does not contain that complete editable project. Renaming or repackaging the `.exe`, DLLs, or `*_Data` folder as an APK will not create an Android application.

## Current status

- [x] Identify engine and exact Unity version
- [x] Confirm archive is a Windows player build
- [ ] Obtain original Unity project, if available
- [ ] Otherwise assess whether assets and managed assemblies can be legally and technically reconstructed into a Unity project
- [ ] Restore scenes, prefabs, materials, input and project settings
- [ ] Build and test an Android APK
- [ ] Add touch controls (later milestone)

## Required next input

The best input is the original Unity project folder or a Unity project export containing at least `Assets/` and `ProjectSettings/`. If those do not exist, reconstruction is a separate reverse-engineering project and cannot be promised as a direct or complete port. Do not commit the supplied commercial/fan-game player archive or extracted copyrighted assets to this repository unless redistribution rights are confirmed.
