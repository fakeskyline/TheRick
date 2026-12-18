# Managed gameplay code map

Source inspected: `Rick and Morty_Data/Managed/Assembly-CSharp.dll` from the supplied Windows build.

This is a **string/symbol inventory**, not a decompilation. It records identifiers visible in the compiled assembly. It does not recover method bodies, serialized field values, object references, or execution order.

## Confirmed gameplay component identifiers

The assembly contains the following component/class names:

- `PlayerMove2D`
- `Collision2D`
- `Boss1`
- `Boss2`
- `FinalBoss`
- `Enemy`
- `EnemyGen`
- `EnemyCount`
- `EnemyBullet`
- `PlayerBullet`
- `SpecialBullet_AI`
- `LevelLoader`
- `SceneControl`
- `PauseMenu`
- `SoundManager`
- `Training`
- `TrainingFin`
- `Lever`
- `Plate`
- `DestroyOnTouch`
- `FadeOnTime`
- `RScreenLight`
- `RScreenLightSc`

## Player behavior identifiers

Identifiers associated with `PlayerMove2D` include:

- Coroutine/state-machine names: `Hitting`, `HitCrouch`, `ShootStand`, `ShootJump`, `ShootCrouch`, `Hurting`, `Reloading`, `Specialing`.
- State/field-like names: `isShootingStand`, `isShootingCrouch`, `isShootingJump`, `canAttack`, `isAttacking`, `isPaused`, `isTraining`, `isDialoguing`, `health`, `jumpPower`, `bulletPower`, `attackTime`, `maxAttackTimer`, `attackDis`, `rickColor`, `mortyColor`.
- Input-related API identifiers include Unity's legacy `Input.GetAxisRaw`, `Input.GetKey`, `Input.GetKeyDown`, and `Input.GetKeyUp`.

These names indicate that the player controller contains separate standing, crouching, and jumping shooting states, plus hit/hurt/reload/special-action flows. Exact controls, timing, damage values, and animation transitions remain unknown until method bodies are decompiled or gameplay is observed.

## Enemy and boss behavior identifiers

- `Boss1`: `Attack_1`, `attack1`, `attackPos1`, `Shooting`, `Calming`, `Hitting`.
- `Boss2`: `Attack_2`, `attack2`, `attackPos2`, `Hurting`, `Hitting`, `Attacking`, `SelectAttackPhase`.
- `FinalBoss`: `Attack_3`, `Attacking`.
- `Enemy`: `Hurtting` (spelling as present in the assembly).
- `EnemyGen`: `LastingBoss`, `Waiting`, `canCreateEnemy`, `enemyCountMax`, `enemyIntervs`.
- Projectile identifiers include `EnemyBullet`, `PlayerBullet`, `SpecialBullet_AI`, `specialBullet`, and `bulletPower`.

The names support the existence of multiple boss attack phases, enemy generation, and distinct player/enemy projectile types. They do not establish the exact attack patterns or balance.

## Scene and UI flow identifiers

Identifiers include `LoadLevel`, `LevelLoader`, `SceneControl`, `retryLevel`, `BackToMenu`, `RetryBtn`, `RetryExitBtn`, `PauseMenuBtn`, `PauseMenu`, `trainingIsFinished`, `isTrainingBtn`, `powerUpScreen`, and `poweringScreen`.

Together with the scene labels documented in [ARCHIVE_INVENTORY.md](ARCHIVE_INVENTORY.md), these suggest a menu/training/gameplay/retry flow. The exact build-index-to-scene mapping is not yet proven from the assembly symbols alone.

## Unity dependencies observed

The gameplay assembly references Unity 2D and runtime APIs including:

- `UnityEngine.Physics2DModule`
- `UnityEngine.CoreModule`
- `UnityEngine.AnimationModule`
- `UnityEngine.AudioModule`
- `UnityEngine.InputLegacyModule`
- `UnityEngine.UI`

The presence of `Rigidbody2D`, `BoxCollider2D`, `CapsuleCollider2D`, `SpriteRenderer`, `Animator`, `Physics2D`, and `RaycastHit2D` confirms that the game uses Unity's 2D physics/rendering stack.

## Recovery implications

1. Recreate the player controller as a state machine, but do not guess its numerical tuning or exact transitions.
2. Preserve separate player/enemy projectile concepts and the three boss component boundaries.
3. Rebuild the scene/UI flow only after scene asset references and build settings are decoded.
4. Keep Unity 2020.3.17f1 as the initial inspection baseline; this inventory does not prove that a recovered project will open without import fixes.
5. The next required technical step is managed assembly decompilation (for example, with ILSpy) and serialized asset export (for example, AssetRipper). Neither has been completed in this environment yet.

## Evidence boundary

All identifiers above were found in the compiled managed assembly's printable strings. This document intentionally does not present guessed C# source code as recovered source.
