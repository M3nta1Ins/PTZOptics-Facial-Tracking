"""Open a local camera and measure video performance without controlling PTZ."""

import argparse
import time

import cv2


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Camera index (0, 1, ...) or stream URL")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    args = parser.parse_args()

    source = int(args.source) if args.source.isdecimal() else args.source
    backend = cv2.CAP_DSHOW if isinstance(source, int) else cv2.CAP_ANY
    cap = cv2.VideoCapture(source, backend)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video source {args.source!r}. Try --source 1 or check its connection.")

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)
    previous = time.perf_counter()
    fps = 0.0
    try:
        while True:
            ok, frame = cap.read()
            now = time.perf_counter()
            if not ok:
                print("Video frame unavailable; stopping safely.")
                break
            instant = 1.0 / max(now - previous, 1e-6)
            fps = instant if fps == 0 else 0.9 * fps + 0.1 * instant
            previous = now
            height, width = frame.shape[:2]
            cv2.putText(frame, f"{width}x{height}  {fps:.1f} FPS  |  Q to quit", (16, 32),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 230, 80), 2, cv2.LINE_AA)
            cv2.imshow("Video test (PTZ control disabled)", frame)
            if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
