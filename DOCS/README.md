# Project documentation

This page describes the current code and points to the step-by-step installation instructions in the root [README](../README.md).

## Current features

- SRC/ptz_tracker/video_test.py opens a local camera or capture device, shows the image size and approximate FPS, and supports optional rotation. It does not control PTZ movement.
- SRC/ptz_tracker/discover.py checks HTTP/HTTPS and common TCP ports for a host you explicitly provide. Its UDP check sends no datagram. A responding port does not prove that a camera protocol is supported.
- Facial detection, facial tracking, and PTZ control are planned work. They are not implemented in this version.

## Camera compatibility

Before planning camera control, confirm the exact camera model, firmware, and enabled control protocols using the camera's own interface and the manufacturer's documentation. Do not use movement commands while compatibility is unknown. Do not include camera credentials, serial numbers, or private network details in questions, logs, screenshots, or repository files.

## Local settings

The camera_config.example.toml file contains generic example values. Copy it to camera_config.toml for local use and edit that local copy only. The local configuration file is ignored by Git, and the current preview and discovery commands use command-line options rather than reading it.

## Development notes

- Python 3.12 on 64-bit Windows is the supported setup described by the repository.
- Dependencies are listed in requirements.txt.
- Create a separate .venv on each computer; do not copy it between machines or commit it.
- Describe what you checked when proposing a change. Do not claim a camera workflow is tested unless it has been tested with the stated hardware and setup.
