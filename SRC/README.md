# Source code

This folder contains the Python package in ptz_tracker/.

- ptz_tracker/face_preview.py detects faces in each frame and draws boxes and confidence scores. Use the run command and options in the root README. This is detection, not continuous person tracking; it does not save video or control PTZ movement.
- ptz_tracker/video_test.py opens a camera or video source and shows frame size and approximate FPS.
- ptz_tracker/discover.py checks network reachability for a host you explicitly supply. It does not send credentials or camera movement commands.

Face preview is processed on the computer running the program. Before running any module, read the installation and safety guidance in the root README. Keep passwords, API keys, serial numbers, private network details, local settings, and recordings out of source files and commits.
