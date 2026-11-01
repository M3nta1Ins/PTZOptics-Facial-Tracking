# Project notes

Use the root [README](../README.md) for installation steps and commands. This page summarizes the code and development guidance. See the [development roadmap](ROADMAP.md) for future goals and official camera protocol references.

## Current capabilities

- SRC/ptz_tracker/face_preview.py uses MediaPipe to detect faces in each frame and draw boxes with confidence scores. It accepts a camera index or video stream URL, plus rotation and confidence options. It does not identify or follow the same person across frames, save video, or control PTZ movement.
- SRC/ptz_tracker/video_test.py opens a camera or video source and displays frame size and approximate FPS. It supports width and height options and does not run face detection or control PTZ movement.
- SRC/ptz_tracker/discover.py checks HTTP/HTTPS and common TCP ports for a host you explicitly provide. Its UDP route check sends no datagram. A responding port does not prove that a camera protocol is supported.

## Camera compatibility and safety

Before planning camera control, confirm the exact model, firmware, and enabled protocols using the camera interface and manufacturer documentation. Face detection is only a preview in this version; do not use movement commands. Do not include camera credentials, serial numbers, or private network details in questions, logs, screenshots, or repository files.

## Configuration

The current tools take settings on the command line; no camera configuration file is required. Keep personal camera notes and local settings out of the repository. Never commit passwords, API keys, serial numbers, or private network addresses.

## Development notes

- Python 3.12 on 64-bit Windows is the supported setup described by the repository.
- Dependencies are listed in requirements.txt. Keep that file limited to packages used by current code or required by its active dependencies.
- Create a separate .venv on each computer; do not copy it between machines or commit it.
- Describe what you checked when proposing a change. Do not claim a camera workflow is tested unless it was tested with the stated hardware and setup.
