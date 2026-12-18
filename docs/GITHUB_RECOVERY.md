# Running recovery on GitHub Actions

The workflow `.github/workflows/recover-unity.yml` downloads the Windows build from a published GitHub Release, then extracts it on a GitHub-hosted runner. No local extraction or build is required.

## Create the Release

1. Open the repository's **Releases** page and choose **Draft a new release**.
2. In **Choose a tag**, enter `v0.1`, then choose **Create new tag: v0.1 on publish`.
3. Set the release title to `Source game archive`.
4. In **Attach binaries by dropping them here or selecting them**, upload the file with this exact name: `Rick&Morty V.01.zip`.
5. Leave **Set as a pre-release** unchecked. Publish the release.

The ZIP is a Release asset, not a file committed into the repository. Keep the repository private if you do not have permission to redistribute the original game files.

## Run recovery

1. Open **Actions → Recover Windows Unity build → Run workflow**.
2. In **Use workflow from**, select the branch containing the workflow (usually `main`).
3. In **release_tag**, enter the release tag: `v0.1`.
4. Click **Run workflow**.
5. When it finishes, open the run and download the `therick-recovery-N` artifact.

The workflow installs UnityPy, exports supported assets and serialized typetrees, then decompiles `Assembly-CSharp.dll` with ILSpy. The artifact is retained for 14 days.

## Android build status

This is the extraction/decompilation stage, not an APK build. The supplied archive is a Windows player build and does not contain a Unity Editor project (`Assets/`, `Packages/`, `ProjectSettings/`). An Android build requires reconstructing and validating that project first. No APK is produced by this workflow.
