# PTZOptics Facial Tracking

A work in progress exploring facial tracking with a PTZOptics camera.

> **Status:** This project currently includes a local video preview and a read-only camera network probe. Facial detection, face tracking, and PTZ movement control are not implemented. Nothing in this repository should move a camera.

## What is here

- **Video preview:** Opens a local camera or capture device and displays its frame size and approximate frame rate.
- **Network discovery:** Checks whether selected camera web and control ports respond. A response does not prove that a protocol is supported.
- **Planned:** Verify camera compatibility, then add facial tracking and carefully bounded controls in separate, testable stages.

## Requirements

- Windows 10 or 11, 64-bit
- 64-bit Python 3.12
- Git for Windows
- A webcam or video capture device for the preview. The PTZOptics camera can be checked on the same local network.

The project pins Python packages in requirements.txt. Each computer should create its own .venv; do not copy or commit a virtual environment.

## Install on Windows

Open PowerShell and run these commands. If the repository is private, sign in to GitHub first.

~~~powershell
git clone https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking.git
Set-Location ./PTZOptics-Facial-Tracking
py -3.12 --version
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./.venv/Scripts/Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
~~~

The execution-policy command applies only to the current PowerShell window. In a new window, return to the project folder and activate the environment again:

~~~powershell
Set-Location ./PTZOptics-Facial-Tracking
./.venv/Scripts/Activate.ps1
~~~

## Try the local video preview

Connect a webcam or video capture device, then run:

~~~powershell
python -m ptz_tracker.video_test --source 0
~~~

If source 0 is not the right device, try 1 or 2. Press **Q** in the preview to close it. The preview does not send camera movement commands. The optional width, height, and rotate settings are described by:

~~~powershell
python -m ptz_tracker.video_test --help
~~~

## Check camera network reachability

Only run this from a computer that is allowed to access the camera's local network. Replace the reserved example address with the camera's address on your own network:

~~~powershell
ping 192.0.2.10
python -m ptz_tracker.discover --host 192.0.2.10
~~~

The probe checks HTTP/HTTPS and common TCP ports and performs a local UDP route check without sending a datagram. It sends no login credentials and no PTZ movement commands. Results only indicate reachability; confirm the exact model, firmware, and enabled protocols in the camera's own documentation and settings.

## Safety and privacy

- PTZ movement is not implemented. Do not assume that a responding port means a command is safe or supported.
- Never commit camera passwords, API keys, serial numbers, private network addresses, local settings, screenshots, logs, or recordings.
- Keep computer-specific values in camera_config.toml or other local files that are ignored by Git. Review the complete change list before committing.
- Do not expose a camera directly to the public internet for this project.

## Contributing

Questions, ideas, documentation, code, and careful testing feedback are welcome. Use [Discussions](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/discussions) for questions and proposals, and [Issues](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/issues) for specific bugs or tasks. See [CONTRIBUTING.md](CONTRIBUTING.md) for review and privacy guidance.

## Move to another computer

Follow the step-by-step [computer transfer guide](GITHUB_AND_TRANSFER.md).

A software license has not been selected yet. Until a LICENSE file is added, do not assume that the code is licensed for reuse or redistribution.
