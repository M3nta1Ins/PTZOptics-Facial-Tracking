# PTZOptics Facial Tracking

A staged Windows project for the PTZOptics camera at `10.1.10.192`. It begins with safe network discovery and a local video preview. **Movement commands are intentionally not implemented yet** because the reported `F16.HI` firmware and enabled protocols must be confirmed first.

## Known device details

- Network address: `10.1.10.192`
- Device name: `PTZopticscamera`
- Reported device type: `F16.HI`
- Camera movement: disabled until the exact model, firmware, and enabled control protocol are confirmed.

## Stage 1 — Prepare Windows

1. Install 64-bit Python 3.12 from [python.org](https://www.python.org/downloads/release/python-31210/). Python 3.12.10 is the final 3.12 release with a Windows installer; later 3.12 releases are source-only security updates. Select **Add python.exe to PATH** in the installer.
2. Install Visual Studio Code if you want an editor: [code.visualstudio.com](https://code.visualstudio.com/).
3. Connect the PC and camera to the same local network. Do not change the camera's IP settings yet.
4. Open PowerShell and create a project folder:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\Documents\ptz-facial-tracker"
Set-Location "$HOME\Documents\ptz-facial-tracker"
```

If you opened this project folder already, use it instead of creating another copy.

## Stage 2 — Create an isolated Python environment

Run these commands from the project folder:

```powershell
py -0p
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
python -c "import cv2, mediapipe, numpy, requests; print('OpenCV', cv2.__version__); print('MediaPipe', mediapipe.__version__); print('NumPy', numpy.__version__); print('Requests', requests.__version__)"
```

If PowerShell blocks activation, run this once in that PowerShell window, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

The `.venv` keeps libraries separate from other projects. Each new PowerShell window needs to enter the project folder and run `.\.venv\Scripts\Activate.ps1` before using the program.

## Stage 3 — Check video before AI or movement

Start with a USB webcam or capture device. Keep the PTZ camera still and use its existing USB/HDMI capture path if available. Run:

```powershell
python -m ptz_tracker.video_test --source 0
```

If device `0` is not the right input, try `1`, then `2`. Press **Q** in the preview to exit. The preview shows FPS and frame size. This does not move the camera.

## Stage 4 — Safely identify network services

Check basic reachability:

```powershell
ping 10.1.10.192
```

Then open `http://10.1.10.192` in a browser on the same network. Sign in locally if needed; **never paste a password into chat or save it in project files**. Find the model and firmware/version page and the Control/Ports page. Record only the displayed model, firmware, whether HTTP control is enabled, and configured VISCA TCP/UDP ports. Do not change settings or click movement controls yet.

Run the project's read-only probe:

```powershell
python -m ptz_tracker.discover --host 10.1.10.192
```

It checks the web page and common ports (HTTP 80, HTTPS 443, VISCA TCP 5678, UDP 1259) for reachability. A responding port does not prove API compatibility; a closed port does not prove the camera lacks a feature. Compare the results with the camera's own web interface.

In PTZOptics Device Manager, enable the **Model** column and verify that `F16.HI` belongs to the device at this IP. The serial number is not needed in code.

## Stage 5 — Confirm the supported control method

Use the camera's own Control/Ports page and exact model/firmware documentation before enabling commands. Current PTZOptics developer docs describe HTTP CGI and VISCA, but commands and endpoints vary. The `F16.HI` label alone is not enough to select a movement command. Do not send PTZ movement commands yet.

Bring back only these non-secret details: exact model displayed by Device Manager or the camera UI, firmware version, and which control protocols/ports are enabled. No password, credential screenshot, or serial number is needed.

## Planned stages after compatibility is verified

1. Add a confirmed read-only camera status call, if this firmware documents one.
2. Add a separate manual, momentary movement test with a physical stop path and conservative speed.
3. Implement dead zone, low-pass smoothing, bounded command rate, stop-on-timeout, and a manual override that immediately disables tracking.
4. Add facial landmarks and centered-target behavior after video and manual control work independently.
5. Add zoom only after proving a safe model-supported range; keep automatic zoom disabled by default.
6. Integrate with OBS using a stable video source and separate controller process; test recovery and shutdown behavior.

## Performance and reliability goals

- Start with modest capture resolution and measure frame rate; do not run inference faster than frames arrive.
- Keep capture, landmark inference, and PTZ command sending decoupled so network delays cannot stall video.
- Use a bounded latest-frame queue and discard stale frames to avoid latency buildup.
- Smooth face-center error and command only outside a dead zone; rate-limit PTZ updates.
- Stop movement on lost face, stale frames, exceptions, shutdown, or manual override.
- Keep credentials out of source control. If authentication is needed, prompt locally and use the documented camera authentication method.

## Project files

- `SRC/ptz_tracker/video_test.py` — local video preview and FPS measurement.
- `SRC/ptz_tracker/discover.py` — non-moving HTTP and port reachability probe.
- `requirements.txt` — pinned starter dependencies for Python 3.12.
- `pyproject.toml` — makes the `ptz_tracker` commands available after editable installation.

## References

- [PTZOptics Developer Tools](https://docs.ptzoptics.com/dev/)
- [HTTP API Getting Started](https://docs.ptzoptics.com/dev/guides/http-api-getting-started/)
- [VISCA Getting Started](https://docs.ptzoptics.com/dev/guides/visca-api-getting-started/)
- [HTTP movement reference](https://docs.ptzoptics.com/dev/http-api/movement/)

These cover protocol families; verify per-model support and camera settings before using movement APIs.

## Move this project to another computer

Use [GITHUB_AND_TRANSFER.md](GITHUB_AND_TRANSFER.md) for the private GitHub repository steps and the second-computer setup. The repository contains source and setup instructions, not the camera's software, a Python installation, or a saved login. Each computer gets its own `.venv`. The second computer must be on a network that can reach the camera.
