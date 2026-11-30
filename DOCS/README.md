# Project notes

Start with the root [README](../README.md) for the simplest Windows setup. The app has a desktop version and PowerShell command-line tools. The packaged Windows preview does not require Python, and the same repository includes the source and build instructions.

## Current software

- `SRC/ptz_tracker/video_test.py` opens a video source and reports frame size and approximate frame rate.
- `SRC/ptz_tracker/face_preview.py` detects faces and draws boxes and confidence scores.
- `SRC/ptz_tracker/tracking.py` estimates a face's position between frames for the live tracker. It does not identify a person.
- `SRC/ptz_tracker/live.py` combines video, tracking, and optional ONVIF pan/tilt control.
- `SRC/ptz_tracker/onvif_adapter.py` checks camera capabilities and builds limited ONVIF movement requests.
- `SRC/ptz_tracker/discover.py` runs a read-only connectivity check for a host supplied by the user.
- `SRC/ptz_tracker/app.py` provides the Windows desktop interface; `cli.py` provides PowerShell commands.

## Camera support and safe testing

Preview video and face detection do not move a camera. Optional movement supports only ONVIF cameras that advertise a compatible profile and bidirectional continuous pan/tilt velocity range. VISCA-only and vendor-specific interfaces are not supported by this build. Zoom, focus, and preset commands are not implemented.

Movement is disabled by default. The CLI requires `--enable-motion`, a password prompt, and typing `MOVE CAMERA`; the app requires an explicit checkbox and confirmation. Keep a trusted broadcast supervisor present for any physical movement test, clear the movement area, and keep the camera's physical stop control available. The development checks used mocks; no physical camera has been moved or verified by this project yet.

Read [the compatibility matrix](COMPATIBILITY.md), [test findings](FINDINGS.md), and [broadcast PC instructions](WINDOWS_BROADCAST_PC.md) before any camera setup. Never add credentials, private addresses, serial numbers, private stream URLs, or recordings to an issue or repository file.

## Development and distribution

Use the root README and `requirements-windows-py312.lock` to set up Python 3.12 on Windows. Run `build_windows_app.ps1` to create the complete one-folder app. Distribute the folder together; the EXE alone is not sufficient. PyInstaller does not hide or protect the Python implementation.

The project owner has not selected a license for the project's own source. Do not assume others may reuse or redistribute it. Third-party dependency licenses are separate; see [third-party notices](THIRD_PARTY_NOTICES.md). The macOS app is a future task; see [the macOS roadmap](MACOS_ROADMAP.md).

