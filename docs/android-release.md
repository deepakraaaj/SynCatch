# Android Release

SynCatch uses Tauri's Android signing flow with a private Java keystore.

> The keystore path `~/.config/missioncontrol/` reflects the current build identifier and is correct as written.

## Local setup

Run:

```bash
./scripts/setup-android-signing.sh
```

This creates:

- a private keystore at `~/.config/missioncontrol/android-upload-keystore.jks`
- a local `src-tauri/gen/android/keystore.properties` file used by Gradle release builds

Both files stay out of git.

## GitHub release secrets

To sync the same signing key to GitHub Actions:

```bash
./scripts/setup-android-signing.sh --github
```

This sets:

- `ANDROID_KEY_ALIAS`
- `ANDROID_KEY_PASSWORD`
- `ANDROID_KEY_BASE64`

## Local Android release build

Install Python 3 and Pillow (`python3 -m pip install 'Pillow>=10'` in a virtual environment).
The release script builds a separate APK for each CPU architecture and a single
Play Store bundle. Choose **app-arm64-release.apk** for most modern phones,
**app-arm-release.apk** for 32-bit ARM devices, or the matching x86 APK for an emulator.
For an ARM64-only local build, append `--target aarch64` to the command below.

Android builds resize the generated mascot sheets to 144 pixels per frame and
omit the standalone OCR binary when the worker already embeds it. All characters
and offline OCR remain bundled. Android extracts compressed libraries on install,
so installed size can exceed download size.

```bash
./scripts/build-android-release.sh
```

To build and then smoke-test the APK on the local emulator:

```bash
./scripts/build-android-release.sh --test-emulator
```

To run the emulator smoke test against an existing APK without rebuilding:

```bash
./scripts/test-android-emulator.sh
```

Artifacts are generated under:

- `src-tauri/gen/android/app/build/outputs/apk/`
- `src-tauri/gen/android/app/build/outputs/bundle/`

## Java requirement

The generated Android project is stable with Java 21. The helper script prefers Java 21 automatically before invoking the Tauri Android build.
