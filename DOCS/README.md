# Project documentation

This page describes the current code and points to the step-by-step installation instructions in the root [README](../README.md).

## Current features

- SRC/ptz_tracker/video_test.py opens a local camera or capture device, shows the image size and approximate FPS, and supports optional rotation. It does not control PTZ movement.
- SRC/ptz_tracker/discover.py checks HTTP/HTTPS and common TCP ports for a host you explicitly provide. Its UDP check sends no datagram. A responding port does not prove that a camera protocol is supported.
- Facial detection, facial tracking, and PTZ control are planned work. They are not implemented in this version.

## Camera compatibility

Before planning camera control, confirm the exact camera model, firmware, and enabled control protocols using the camera's own interface and the manufacturer's documentation. Do not use movement commands while compatibility is unknown. Do not include camera credentials, serial numbers, or private network details in questions, logs, screenshots, or repository files.

## Configuration

The current tools take settings on the command line; no camera configuration file is required. Keep any personal camera notes or local settings out of the repository. Never commit passwords, API keys, serial numbers, or private network addresses.

## Development notes

- Python 3.12 on 64-bit Windows is the supported setup described by the repository.
- Dependencies are listed in requirements.txt.
- Create a separate .venv on each computer; do not copy it between machines or commit it.
- Describe what you checked when proposing a change. Do not claim a camera workflow is tested unless it has been tested with the stated hardware and setup.
