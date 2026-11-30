"""PowerShell-friendly command line runner for safe face tracking."""

from __future__ import annotations

import argparse
import asyncio
import getpass
import threading

import cv2

from ptz_tracker.live import LiveSettings, run_live


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Capture index or OpenCV-supported video stream")
    parser.add_argument("--confidence", type=float, default=0.6)
    parser.add_argument("--dead-zone", type=float, default=0.08)
    parser.add_argument("--smoothing", type=float, default=0.25)
    parser.add_argument("--host", help="ONVIF camera IP or DNS name (no URL)")
    parser.add_argument("--port", type=int, default=80, help="ONVIF device service port")
    parser.add_argument("--username", help="Camera username; password is prompted locally")
    parser.add_argument("--enable-motion", action="store_true",
                        help="Adult broadcast supervisor only; enable bounded pan/tilt on a verified camera")
    parser.add_argument("--invert-pan", action="store_true")
    parser.add_argument("--invert-tilt", action="store_true")
    args = parser.parse_args()

    password = ""
    if args.enable_motion:
        if not args.host or not args.username:
            parser.error("--enable-motion requires --host and --username")
        print("Physical camera movement is only for a responsible adult broadcast supervisor.")
        print("Check the camera instructions, clear the area, and keep the physical stop control ready.")
        password = getpass.getpass("Camera password (not saved): ")
        print("Motion stays disabled until you type MOVE CAMERA.")
        if input("Adult supervisor: type MOVE CAMERA to continue, or press Enter to cancel: ").strip() != "MOVE CAMERA":
            raise SystemExit("Cancelled. No camera movement was sent.")

    settings = LiveSettings(args.source, args.confidence, args.dead_zone, args.smoothing,
                            args.enable_motion, args.host or "", args.port,
                            args.username or "", password, args.invert_pan, args.invert_tilt)
    stop_event = threading.Event()

    def on_frame(frame, decision) -> None:
        height, width = frame.shape[:2]
        if decision.face:
            face = decision.face
            x1, y1 = int(face.x * width), int(face.y * height)
            x2, y2 = int((face.x + face.width) * width), int((face.y + face.height) * height)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (40, 230, 80), 2)
        label = "PTZ enabled" if args.enable_motion else "Preview only — PTZ disabled"
        cv2.putText(frame, f"{label} | target={'yes' if decision.has_target else 'no'} | Q to stop",
                    (16, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (40, 230, 80), 2, cv2.LINE_AA)
        cv2.imshow("PTZ Facial Tracker", frame)
        if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
            stop_event.set()

    def on_status(message: str) -> None:
        print(message)

    try:
        asyncio.run(run_live(settings, stop_event, on_frame, on_status))
    except KeyboardInterrupt:
        stop_event.set()
        print("Stopped by keyboard interrupt")
    except Exception as exc:
        # Deliberately avoid printing exception text that could contain device secrets.
        print(f"Could not start or continue tracking ({type(exc).__name__}). Check the host, credentials, and logs locally.")
        raise SystemExit(1) from None
    finally:
        cv2.destroyAllWindows()

