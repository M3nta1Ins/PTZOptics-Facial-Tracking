# Development roadmap

**Work in progress.** This document lists future goals. It does not describe features that are already implemented. For current commands and setup, see the root [README](../README.md).

## Current stage

The project has a video preview, a frame-by-frame face detection preview, and a read-only network reachability probe. Face detection draws boxes and confidence scores; it does not follow a person across frames. No code in the current version sends PTZ movement commands or saves preview video.

## Planned stages

1. **Confirm video and detection behavior.** Use a webcam, capture device, or supported stream. Measure preview performance and check face detection before connecting any movement behavior.
2. **Verify camera compatibility.** Confirm the exact camera model, firmware, enabled control protocol, and configured transport using the camera interface and matching manufacturer documentation. A reachable port alone does not establish protocol support.
3. **Add any status query separately.** If the exact camera documentation supports a safe read-only status request, implement and verify it without movement commands.
4. **Design manual movement controls.** Only after compatibility is confirmed, add a separate, user-controlled, momentary movement test with conservative bounds and an immediate physical or software stop path. Verify stop behavior before automatic control.
5. **Add guarded tracking in its own stage.** Keep camera capture, face processing, and command sending independent so delays cannot stall video. Use a dead zone, smoothing, bounded command rate, and manual override. Stop movement when the face is lost, frames become stale, an error occurs, the program closes, or the user overrides it.
6. **Consider zoom and integrations later.** Add zoom or OBS integration only after the relevant model-supported behavior is independently verified. Automatic zoom should remain off by default.

## Performance and reliability goals

- Start with modest capture resolution and measure frame rate; do not process faster than frames arrive.
- Keep only the newest useful frame so slow processing cannot build up delay.
- Keep network command delays from blocking video capture or display.
- Stop safely on lost faces, stale frames, timeouts, errors, shutdown, and manual override.
- Keep camera credentials out of source control. If authentication becomes necessary, use the documented method and handle credentials locally.

## Current source files

- SRC/ptz_tracker/face_preview.py — frame-by-frame face detection preview.
- SRC/ptz_tracker/video_test.py — camera or video preview with frame size and FPS.
- SRC/ptz_tracker/discover.py — read-only reachability checks for a host supplied by the user.
- requirements.txt — pinned runtime packages.
- pyproject.toml — Python package configuration for editable installation.

## Official protocol references

Read the guide for the selected protocol and verify support for the exact camera model and firmware before implementing any control:

- [PTZOptics developer documentation](https://docs.ptzoptics.com/dev/)
- [Choose a camera control protocol](https://docs.ptzoptics.com/dev/guides/choosing-a-control-protocol/)
- [HTTP API getting started](https://docs.ptzoptics.com/dev/guides/http-api-getting-started/)
- [VISCA getting started](https://docs.ptzoptics.com/dev/guides/visca-api-getting-started/)
- [HTTP movement reference](https://docs.ptzoptics.com/dev/http-api/movement/)

These references describe protocol families and commands; they do not establish that a particular command is safe or supported by every model. Keep the repository's current safety limits in place while the project is under development.
