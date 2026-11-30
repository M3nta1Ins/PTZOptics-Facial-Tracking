# Set up and preview on the broadcast PC

The laptop used for this chat is not connected to the camera network. The first check should be a preview on the **broadcast PC** with a responsible adult or broadcast supervisor nearby. These steps do not move the camera.

## Easiest option: use the Windows app

1. Download `PTZFacialTracker-Windows-x64-preview-v0.1.0-preview1.zip` from the [Windows preview release](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/releases/tag/v0.1.0-preview1).
2. Copy the ZIP to the broadcast PC using an approved USB drive or shared folder. Extract it and keep the full `PTZFacialTracker` folder together.
3. Open `START_HERE_15_MINUTES.md` in that folder and follow the preview-only checklist.
4. Leave **Enable camera pan/tilt tracking** unchecked. Do not enter camera credentials.

The app folder is about 621 MB. The program is unsigned. If Windows shows a security warning, stop and ask the broadcast supervisor or IT staff to review it. Do not disable Windows security or bypass the warning.

## Optional: run from PowerShell

This path installs Python and is intended for a developer or IT helper. Use 64-bit Python 3.12 on the broadcast PC. Do not copy a `.venv` folder from a different computer.

From PowerShell in the repository folder, create the local environment and install the pinned packages:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-windows-py312.lock
.\.venv\Scripts\python.exe -m pip install --no-build-isolation --no-deps -e .
```

Run preview-only commands:

```powershell
.\.venv\Scripts\ptz-tracker-video.exe --source 0
.\.venv\Scripts\ptz-tracker-faces.exe --source 0
.\.venv\Scripts\ptz-tracker-run.exe --source 0
.\.venv\Scripts\ptz-tracker-app.exe
```

Try source `1` and then `2` if source `0` is not the capture device. Press **Q** to stop a command-line preview. In the app, click **Stop** when finished. If a workplace policy blocks a step, ask the broadcast supervisor or IT staff; do not lower security settings.

## Camera movement

The beginner steps above are preview-only. Keep the movement option off and do not enter camera credentials. This build has an optional ONVIF pan/tilt adapter, but no physical camera has been moved or verified by this project. It does not support every PTZ camera, and it does not control zoom, focus, or presets.

Any physical camera movement test must be planned and operated by a responsible adult broadcast supervisor after checking the exact camera and manufacturer instructions. The movement area must be clear, the physical camera stop control must be ready, and the supervisor should use the broadcast PC directly. Stop the test if behavior is unexpected. Do not share camera passwords, private addresses, or pictures of the broadcast room in a report.

## Build the app from source

After a developer or IT helper confirms the preview works, run `build_windows_app.ps1` from the repository folder. It uses `requirements-windows-build-py312.lock` and creates `dist\PTZFacialTracker`. Distribute the entire folder, not only `PTZFacialTracker.exe`. The `DOCS` folder and third-party license texts are included. PyInstaller does not hide or protect the Python implementation.

## What has and has not been checked

The source compiled, command help worked, the tracking logic and ONVIF stop paths were checked with mocks, and the packaged EXE stayed open during an eight-second startup check. That did not test video or face detection inside the packaged app. No physical camera test has been recorded. The development laptop could not reach the broadcast PC's camera.

## Troubleshooting

- **No video:** close other software using the capture device, then try source `1` or `2`. Check with the broadcast supervisor or IT staff if none work.
- **No face box:** check lighting and framing. Keep movement disabled while troubleshooting.
- **Windows security warning:** stop and ask the broadcast supervisor or IT staff to verify the unsigned app. Do not bypass the warning.
- **A step is blocked by workplace policy:** ask the broadcast supervisor or IT staff rather than changing security settings.

