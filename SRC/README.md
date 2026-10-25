# Source code

This folder contains the Python package in ptz_tracker/.

- ptz_tracker/video_test.py opens a local camera or capture device and shows a live preview with frame size and approximate FPS. Press Q to close it.
- ptz_tracker/discover.py performs read-only network reachability checks for an explicitly supplied camera host. It does not send credentials or movement commands.

Face detection, facial tracking, and PTZ movement control have not been implemented. Follow the installation steps and current safety notes in the root README before running either module. Keep passwords, API keys, serial numbers, private network details, local settings, and recordings out of source files and commits.
