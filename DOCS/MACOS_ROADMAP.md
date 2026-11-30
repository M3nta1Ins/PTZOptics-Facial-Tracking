# macOS build (lower priority)

The tracker core and Tk interface are written in cross-platform Python, but the Windows setup is the priority. No macOS application bundle has been built or validated yet.

The macOS follow-up should:

1. Verify supported Python, OpenCV, MediaPipe, and Tk versions on the target macOS release and processor architecture (Apple Silicon and Intel may need separate checks).
2. Build and test on a Mac; a Windows machine cannot produce a native, signed macOS `.app` reliably.
3. Recheck camera permission prompts and local-network privacy permissions for video and ONVIF access.
4. Package the same `ptz-tracker-app` entry point as a separate `.app`, with bundled ONVIF WSDLs and third-party notices.
5. Test USB capture, RTSP input, target loss, app close, and PTZ Stop behavior on real macOS hardware before release.

The macOS app should share the tracking and ONVIF modules; it should not fork camera-control logic.

