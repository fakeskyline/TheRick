# Running recovery on GitHub Actions

The workflow `.github/workflows/recover-unity.yml` performs extraction and managed-code decompilation on a GitHub-hosted Ubuntu runner. It does not use a local workstation.

## Required input

Place the original Windows build archive in the repository at:

`input/Rick&Morty V.01.zip`

Do not commit extracted game assets or decompiled third-party code to the public repository. The workflow reads the archive from the checkout and publishes its output only as a temporary Actions artifact (14-day retention).

## Run

1. Upload the ZIP to `input/Rick&Morty V.01.zip` in the repository.
2. Open **Actions → Recover Windows Unity build → Run workflow**.
3. Keep the default archive path and start the run.
4. Download the `therick-recovery-N` artifact after the run completes.

The workflow installs UnityPy from `requirements.txt`, extracts supported serialized assets and typetrees, then uses ILSpy to decompile `Assembly-CSharp.dll`.

## Android build status

This workflow is an extraction/decompilation stage, not an APK build. The supplied archive is a Windows player build and does not contain a Unity Editor project (`Assets/`, `Packages/`, `ProjectSettings/`). An Android build becomes possible only after a Unity project is reconstructed and its scenes, references, scripts, and mobile input are validated. No APK is produced or claimed by this workflow.