# Source code

This folder contains the `ptz_tracker` Python package.

- `ptz_tracker/face_preview.py` detects faces and draws boxes and confidence scores.
- `ptz_tracker/tracking.py` estimates the face position across frames; it does not identify a person.
- `ptz_tracker/video_test.py` opens a video source and reports frame size and approximate FPS.
- `ptz_tracker/discover.py` performs read-only network reachability checks for a host supplied by the user.
- `ptz_tracker/live.py`, `onvif_adapter.py`, and `camera.py` connect the video/tracking loop to the opt-in ONVIF pan/tilt adapter.
- `ptz_tracker/app.py` provides the desktop UI; `cli.py` provides command-line entry points.

Read the root [README](../README.md) and [broadcast PC instructions](../DOCS/WINDOWS_BROADCAST_PC.md) before use. The first test is preview-only. Any physical camera movement test must be planned and operated by a responsible adult broadcast supervisor. Keep passwords, API keys, serial numbers, private network details, and recordings out of source files and commits.

