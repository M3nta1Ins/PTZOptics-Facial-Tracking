# Run findings

This file is the public-safe lab log for reproducible software and camera compatibility findings. Use UTC dates. Never record credentials, serial numbers, private IP addresses, private stream URLs, screenshots containing secrets, or raw network dumps.

## Software checks

| Date (UTC) | Platform / Python | Command or check | Result | Notes |
|---|---|---|---|---|
| 2026-11-15 | Windows / Python 3.12.10 | Compile source, editable package build/install, import from outside the checkout, all CLI help, tracker smoke check, source-label and host validation | Passed; all three CLI help commands displayed, package imported from the installed source path, centered/off-center tracking outputs matched expectations, motion defaulted to disabled, and URL credentials were omitted from source labels | Help and smoke checks do not prove long-running camera behavior |
| 2026-11-15 | Windows / Python 3.12.10 | Open capture index 0 and run one frame through MediaPipe | Frame received at 640x480; detector initialized; zero detections in the sampled frame | No frame was saved. MediaPipe returned no detections for this one sampled frame. Not a sustained preview or accuracy test. |
| 2026-11-15 | Windows / Python 3.12.10 | Read-only network discovery of configured test camera | HTTP/HTTPS and common TCP ports timed out; UDP route existed, service unverified | No datagram or camera control command was sent. The camera may be offline, unreachable from this computer, or using different ports; this result does not identify the model or protocol. |
| 2026-11-15 | Windows / Python 3.12.10 | ONVIF SOAP request construction against bundled WSDL and mocked video/control loop | Move payload serializes with discovered velocity space, 15% speed bound, short timeout, no zoom; mock tracker generated move and Stop requests after simulated target loss and shutdown | No camera command was sent to physical hardware. This checks request construction and safety paths only. |
| 2026-11-15 | Windows / Python 3.12.10 | Tk desktop app initialization and entry-point help | Passed; app UI initialized and PowerShell runner options displayed | UI was initialized without connecting to a camera. |
| 2026-11-16 | Windows 11 / Python 3.12.10 / PyInstaller 6.22.3 | Build one-folder desktop app and launch packaged executable | Build succeeded; 2,135 packaged runtime files totaling 620.6 MB before five explanatory Markdown files were copied in; executable remained running during an 8-second startup check, then the check harness terminated it | Optional hidden-import warnings for MediaPipe/Torch, pycparser, and SciPy appeared. Startup check did not visually inspect the window, open video, run face detection, connect to ONVIF, or move a camera. |
| 2026-11-30 | Windows 11 / Python 3.12.10 / PyInstaller 6.22.3 | Rebuild the one-folder app with adult-supervisor movement warning | Packaging completed, but the startup check found the EXE exited without opening a window. The build entry file defined the UI function but did not call it when launched as a script; this bundle was not released | Optional-import warnings also named MediaPipe/Torch, pycparser generated tables, and SciPy `_cdflib`. No video, ONVIF connection, or physical movement was tested. |
| 2026-11-30 | Windows 11 / Python 3.12.10 / PyInstaller 6.22.3 | Rebuild after adding the app entry-point call; launch packaged EXE | Build succeeded; the idle desktop window titled `PTZ Facial Tracker` opened within 20 seconds and stayed open until the check closed it | Preview was not started. No video, ONVIF connection, or physical camera movement was tested. |

## Camera checks

For each camera, record a vendor/model label and firmware version only when safe to share. Describe connection paths by type (for example USB capture or ONVIF Profile T), not by private host or credential-bearing URL.

| Date (UTC) | Vendor/model | Firmware | Video path | Read-only result | PTZ result | Limitations |
|---|---|---|---|---|---|---|
| _No physical PTZ movement checks recorded yet_ | | | | | | |

## Entry template

```text
Date (UTC):
Application version / commit:
OS and Python version:
Camera vendor/model (optional):
Firmware (optional):
Video path:
Command or steps:
Observed result:
Expected result:
Limitations or follow-up:
Privacy review complete (yes/no):
```

