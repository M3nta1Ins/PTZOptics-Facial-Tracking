# Compatibility plan and matrix

This matrix records observed results, not assumptions. A port response, product-family label, or standards logo is not proof that a particular command works on a particular firmware.

| Connection path | Current support | What it proves | Limitations |
|---|---|---|---|
| USB/UVC capture | Preview implemented | OpenCV can open and read frames from a local device | Backend, driver, format, and index vary by OS |
| RTSP/HTTP video stream | Preview may work | Installed OpenCV backend can decode the supplied stream | Codec, URL format, TLS, and authentication vary; authenticated URLs are not yet safe to store |
| HTTP/HTTPS reachability | Read-only probe | An HTTP server responded or rejected a request | Does not identify a camera API or support PTZ |
| VISCA TCP | Port reachability only | A TCP connection was accepted on the checked port | Does not establish VISCA compatibility or safe movement |
| VISCA UDP | Local route check only | The host could be selected as a UDP route | No packet is sent; service is not verified |
| ONVIF PTZ | Adapter implemented; not yet physically tested | The software checks for a media profile, PTZ service, and bidirectional continuous pan/tilt velocity range before enabling movement | Depends on camera firmware and network settings; request construction was checked with mocks, but physical behavior must be tested on each model/firmware |
| Vendor-specific HTTP/VISCA | Planned adapters | Exact documented controls for a verified model/firmware | Requires model-specific documentation and physical stop testing |

## Release gates for a PTZ adapter

1. Identify the device and firmware without storing its serial number or credentials.
2. Discover advertised features and coordinate spaces; do not guess defaults.
3. Keep motion disabled unless a responsible adult broadcast supervisor operates a planned test on a verified compatible camera.
4. Validate speed, duration, rate, and command values before sending anything.
5. Issue ONVIF Stop on lost face, stale video, command failure, shutdown, and manual override.
6. A responsible adult supervisor confirms physical behavior at conservative speed in a clear area and verifies direction and stop behavior.
7. Record model family, firmware range, protocol settings, result, and limitations here without secrets or private addresses.

## Tested devices

The adapter is not certified for any physical camera yet. No PTZ movement test has been recorded. Add a row only after reproducing the checks above:

| Vendor/model | Firmware | Video path | Control adapter | Test date | Result / limits |
|---|---|---|---|---|---|
| _No PTZ movement tests recorded yet_ | | | | | |

