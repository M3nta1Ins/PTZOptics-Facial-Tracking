# Development roadmap

This roadmap lists follow-up work, not claims that a feature has already been verified.

## Current stage: Windows preview

The repository has a Windows desktop app, PowerShell commands, local face detection and tracking, a preview bundle, and an opt-in ONVIF pan/tilt adapter. Software paths were checked with mocks and a short packaged-app startup check. A physical PTZ camera has not been moved or verified. Compatibility varies by model, firmware, protocol configuration, video backend, and capture device.

## Next stages

1. **Run the supervised broadcast-PC preview.** Confirm the right video source opens and face detection is visible before considering movement.
2. **Document one exact camera setup.** Record only public-safe model-family, firmware, protocol, and outcome details in `COMPATIBILITY.md`. Never commit credentials, IP addresses, serial numbers, or private streams.
3. **Complete supervised ONVIF commissioning.** Verify supported capability discovery, direction, conservative speed, and Stop behavior with a trusted broadcast supervisor, a clear movement area, and physical stop control.
4. **Improve compatibility.** Add separately tested adapters for specific protocols and devices only when there is a safe, documented interface. Do not infer support from a reachable port.
5. **Improve release packaging.** Verify third-party license texts and notices for every bundled dependency, then consider signing and a smaller installer.
6. **Build for macOS.** Test permissions, camera capture, ONVIF access, and packaging on real Macs. See `MACOS_ROADMAP.md`.

## Ongoing reliability goals

- Keep movement disabled by default and limited to capabilities advertised by the camera.
- Stop on target loss, stale frames, control errors, application shutdown, and manual stop.
- Keep camera capture, face processing, and movement requests responsive when one component stalls.
- Record exact reproduction steps and limitations for every compatibility claim.
- Keep all camera credentials and private network information local.

