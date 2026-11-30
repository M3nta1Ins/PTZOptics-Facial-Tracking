# PTZOptics Facial Tracking

A Windows preview app for face detection and optional PTZ camera tracking. The program and Windows download are in this existing repository; you do not need to create another one.

## Start here: preview the app on the broadcast PC

The laptop used for this chat is not connected to the camera network. Do these steps on the **broadcast PC** with a responsible adult or broadcast supervisor nearby. The first test only opens video and detects faces; it does not move the camera.

1. Download `PTZFacialTracker-Windows-x64-preview-v0.1.0-preview1.zip` from the [Windows preview release](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/releases/tag/v0.1.0-preview1).
2. Copy the ZIP to the broadcast PC using an approved USB drive or shared folder, then extract it. Keep the entire `PTZFacialTracker` folder together; the EXE needs the other files beside it.
3. Open `START_HERE_15_MINUTES.md` in that folder and follow its preview-only steps.
4. Leave **Enable camera pan/tilt tracking** unchecked. Do not enter camera credentials during the preview test.

The app folder is about 621 MB and the program is unsigned. If Windows displays a security warning, stop and ask the broadcast supervisor or IT staff to check it. Do not turn off Windows security or bypass the warning.

## What the program does

- Shows video from USB/UVC capture devices and video streams supported by the local OpenCV backend.
- Detects faces locally with MediaPipe and follows a face position across frames. It does not identify a person. The program does not save or upload video.
- Offers a read-only network check for a host supplied by the user.
- Includes an optional ONVIF **pan and tilt only** adapter. The adapter checks that a camera advertises a supported continuous pan/tilt capability before it can send movement.
- Provides a Windows desktop app and PowerShell command-line tools that use the same tracking code.

## Camera compatibility and movement safety

PTZ cameras do not all use the same control protocol. This build supports only ONVIF cameras that expose a compatible media profile and bidirectional continuous pan/tilt velocity range. VISCA-only and vendor-specific interfaces are not supported. Zoom, focus, and presets are not controlled.

Movement starts disabled. The app has additional confirmations and limits, but those safeguards do not prove that a camera is safe or compatible. Mocked software checks passed, but this project has **not moved or verified a physical PTZ camera**. Any physical movement test must be planned and operated by a responsible adult broadcast supervisor after checking the exact camera documentation. Keep the area clear and the camera's physical stop control ready. The 15-minute quick start is preview-only.

See [camera compatibility](DOCS/COMPATIBILITY.md), [test findings](DOCS/FINDINGS.md), and [broadcast PC instructions](DOCS/WINDOWS_BROADCAST_PC.md) for details and limitations.

## Use the source with PowerShell

This optional path is for someone comfortable installing Python. Use 64-bit Python 3.12 on Windows. From the repository folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-windows-py312.lock
.\.venv\Scripts\python.exe -m pip install --no-build-isolation --no-deps -e .
```

Start with preview only:

```powershell
.\.venv\Scripts\ptz-tracker-video.exe --source 0
.\.venv\Scripts\ptz-tracker-faces.exe --source 0
.\.venv\Scripts\ptz-tracker-run.exe --source 0
.\.venv\Scripts\ptz-tracker-app.exe
```

Try video source `1` or `2` if `0` is not the capture device. Press **Q** to stop the command-line preview. Keep the app's movement option off. If Windows or workplace policy blocks a step, stop and ask the broadcast supervisor or IT staff; do not lower system security settings.

## Build the Windows app

After the source version works, run `build_windows_app.ps1` from the repository folder. It creates `dist\PTZFacialTracker`. Distribute the complete folder, not just `PTZFacialTracker.exe`. The build includes the `DOCS` folder and third-party notices. PyInstaller makes the app easier to run without Python; it does not hide or protect the Python implementation.

## Test status and future work

The app was built on Windows 11 with Python 3.12.10. Source checks, command help, mocked ONVIF requests and stop behavior passed. The packaged EXE stayed open during an eight-second startup check. That did not test video or face detection in the packaged app. No physical camera movement has been tested. The development laptop cannot reach the broadcast PC's camera.

The macOS app is a lower-priority future task and has not been built or tested. See [the macOS roadmap](DOCS/MACOS_ROADMAP.md).

## Privacy and project license

Face detection runs locally. No telemetry or video upload is implemented. Never upload camera passwords, private addresses, serial numbers, credential-bearing video URLs, private screenshots, or recordings. `camera_config.example.toml` is illustrative only; the app does not read it as active settings.

The project does not yet have a selected license for its own source. Do not assume public access gives permission to reuse or redistribute that source. Third-party components have separate licenses; the full collected notices are in [DOCS/THIRD_PARTY_LICENSES.txt](DOCS/THIRD_PARTY_LICENSES.txt) and the summary is in [DOCS/THIRD_PARTY_NOTICES.md](DOCS/THIRD_PARTY_NOTICES.md).

