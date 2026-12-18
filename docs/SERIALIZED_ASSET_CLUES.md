# Serialized asset name clues

Source inspected: printable strings in the extracted `sharedassets*.assets` files and `globalgamemanagers.assets`.

This is a **preliminary name scan**, not a parsed Unity object inventory. The strings help identify likely asset groups, but do not prove each object's type, exact scene ownership, dimensions, or complete dependencies. A Unity-aware parser/exporter is still required.

## Shared asset group 1 — font

`sharedassets1.assets` contains the font name `Minecraft` and font metadata identifying `CraftronGaming:Minecraft`, style `Medium`. This appears to be a bundled font asset.

## Shared asset group 2 — menu and training UI

Names visible in `sharedassets2.assets` include:

- `PlayBtn`, `TrainingBtn`, `supportBtn`
- `Menu Bg`
- `Play 2`, `Play 3`
- `training 1`, `training 2`, `training 3`
- `support`, `support 2`, `support 3`
- `menu sound`, `select`

These names align with the menu/training labels found in the scene files.

## Shared asset group 3 — player/training animation and effects clues

Names visible in `sharedassets3.assets` include:

- Player/action-like labels: `s stand 1`, `run N`, `run A 2`, `run 1`, `run 4`, `idle 1`, `Jump Shoot 1a`, `shoot Jump 2`
- Hit/hurt labels: `hurt 1`, `hurt 2`, `hurt 3`, `hit 1`, `hit 2`, `hit B 1`, `hit B 2`, `hit B 3`, `crouch Hit 2`, `crouch Hit 3`
- Other labels: `kick 2`, `kick 3`, `spit 3`, `power up 4`, `Lever 2`, `MuzzleFX`, `heart 1`, `Outro 3`

The names suggest multiple animation clips/frames and effects, but their exact object types and associations have not yet been decoded.

## Shared asset group 4 — gameplay UI, dialogue, and environment clues

Names visible in `sharedassets4.assets` include:

- `Pause Menu Bg`, `level`, `ground`
- `Morty`, `Rick face`, `Rick_D_On`, `Rick_D_idle`
- `Doaloge_2`, `Dialouge_1` (spellings as stored)
- `Sound On`, `Sound Off`, `SoundOn`, `SoundOff`
- `Dialogue_On`, `Dialogue_Off`
- `Back 1`, `Back 2`, `Exit 1`, `Exit 2`
- `bg music`

Animation transition labels for dialogue, back, and exit UI are also present.

## Shared asset group 5 — boss/combat animation and HUD clues

Names visible in `sharedassets5.assets` include:

- `intro 2`
- `Hurt 3`, `hurt A 1`, `Hurt A 2`, `Hurt B 2`, `hurt 1`, `hurt 2`
- `Hit 2`, `Hit 3`, `hit A 5`, `hit B_1`, `hit B_2`, `hit B_3`, `hit B_4`, `hit C_1`, `hit C_2`
- `run 1`, `run 2`, `run 5`, `run 6`, `idle 1`, `idle 2`, `idle 3`, `idle 4`
- `shoot_1`, `shoot_3`, `shoot_5`, `shoot_6`
- `spin_4`, `spin_5`, `spin_6`, `spin_8`
- `attack B 3`, `attack C 3`
- `energy BG`, `energy Icon`

These clues indicate a larger combat animation set and energy HUD assets. The precise character/boss mapping remains unverified.

## Shared asset group 6 — retry/exit UI

Names visible in `sharedassets6.assets` include:

- `retry 1`, `retry 1_`, `retry 2`, `retry 3`, `retry 5`
- `Exit 2`, `Exit 3`, `Exit 4`, `Exit 5`, `Extit 1` (stored spelling)
- `Exit Idle`, `exit on`
- `retry menu sound`

These names align with the retry/menu scene labels already recorded in the archive inventory.

## Global metadata

`globalgamemanagers.assets` contains assembly/type references for Unity UI, TextMeshPro, Timeline, 2D Animation, 2D IK, SpriteShape, and Unity Mathematics packages. This indicates the player build was assembled with those Unity package components available; it does not mean every package is used by the game's own scripts.

## Next parsing requirement

Use AssetRipper or UnityPy to produce a typed object inventory with object path IDs, class IDs, names, and dependencies. Then export textures/audio/animation data and correlate exported objects with these string clues. Do not treat this text scan as a substitute for the serialized object table.
