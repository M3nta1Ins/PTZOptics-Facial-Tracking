# PTZOptics Facial Tracking

**Work in progress.** This project is being built in stages for experimenting with face detection and, eventually, safe PTZ camera tracking.

## Current status

The current code can preview a camera or video stream, detect faces in each frame, and check whether an explicitly supplied host responds on common web and control ports. Face detection is a visual preview only. The program does **not** track a person across frames or send pan, tilt, or zoom commands. Nothing in this version should move a camera.

## What is included

- **Video preview:** Opens a camera or video source and shows its image size and approximate frame rate.
- **Face detection preview:** Uses MediaPipe to find faces frame by frame and draw boxes with confidence scores. Detection runs on the computer running the program; the preview does not save frames or detection results.
- **Network reachability check:** Performs read-only checks against a host you specify. A response does not confirm that the camera supports a particular control protocol.
- **Planned work:** Validate supported camera streams, then investigate continuous face tracking and carefully bounded PTZ controls as separate stages.

## Requirements

- Windows 10 or 11, 64-bit
- 64-bit Python 3.12
- Git for Windows
- A webcam, capture device, or compatible video stream for preview

Dependencies are pinned in requirements.txt. Each computer needs its own .venv; do not copy or commit a virtual environment.

## Install on Windows

Open PowerShell and run:

```powershell
git clone https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking.git
Set-Location ./PTZOptics-Facial-Tracking
py -3.12 --version
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./.venv/Scripts/Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

The execution-policy command applies only to that PowerShell window. In a new window, return to the project folder and activate the environment again:

```powershell
Set-Location ./PTZOptics-Facial-Tracking
./.venv/Scripts/Activate.ps1
```

## Try the video preview

Connect a camera or capture device, then run:

```powershell
python -m ptz_tracker.video_test --source 0
```

If source 0 is not the right device, try 1 or 2. Press **Q** to close the window. Use ```python -m ptz_tracker.video_test --help``` for its width and height options.

## Try face detection

Run:

```powershell
python -m ptz_tracker.face_preview --source 0
```

The preview shows detected faces and confidence scores. Optional settings are ```--rotate 90``` (also accepts 0, 180, or 270) and ```--confidence 0.6``` (a value from 0 to 1). Press **Q** to close it. Face detection is not person tracking, and the program does not control camera movement.

## Check camera network reachability

Only run this from a computer that is allowed to access the camera's local network. Replace the example address with the camera's address on your own network:

```powershell
ping 192.0.2.10
python -m ptz_tracker.discover --host 192.0.2.10
```

The address above is reserved for documentation; it is only a placeholder. The probe checks HTTP/HTTPS and common TCP ports. Its UDP route check sends no datagram. It sends no login credentials or movement commands. Results indicate reachability only; confirm the camera model, firmware, and supported protocols in the manufacturer's documentation.

## Safety and privacy

- Face preview is processed on the computer running it. The program does not save frames or detection results.
- PTZ movement is not implemented. Do not assume a responding port means a command is safe or supported.
- Never commit camera passwords, API keys, serial numbers, private network addresses, local settings, screenshots, logs, or recordings.
- Do not expose a camera directly to the public internet for this project.

## Contributing

Questions, ideas, documentation, careful testing feedback, and code contributions are welcome. Use [Discussions](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/discussions) for questions and proposals, and [Issues](https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking/issues) for specific bugs or tasks. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidance.

## Move to another computer

Follow the [computer transfer guide](GITHUB_AND_TRANSFER.md). A software license has not been selected yet, so do not assume the code is licensed for reuse or redistribution.
