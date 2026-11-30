"""Open a local camera and measure video performance without controlling PTZ."""

import argparse
import time
from urllib.parse import urlsplit

import cv2


def source_label(source: int | str) -> str:
    """Describe a source without exposing local paths or URL credentials."""
    if isinstance(source, int):
        return f"camera index {source}"
    parsed = urlsplit(source)
    if parsed.scheme and parsed.hostname:
        return f"{parsed.scheme} stream (address and credentials hidden)"
    return "configured video source"


def positive_dimension(value: str) -> int:
    """Bound requested capture dimensions before passing them to OpenCV."""
    try:
        dimension = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a whole number") from exc
    if not 1 <= dimension <= 7680:
        raise argparse.ArgumentTypeError("must be between 1 and 7680 pixels")
    return dimension


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Camera index (0, 1, ...) or stream URL")
    parser.add_argument("--width", type=positive_dimension, default=1280)
    parser.add_argument("--height", type=positive_dimension, default=720)
    parser.add_argument(
        "--rotate",
        type=int,
        choices=(0, 90, 180, 270),
        default=0,
        help="Rotate the preview clockwise without changing the camera (0, 90, 180, or 270 degrees)",
    )
    args = parser.parse_args()

    source = int(args.source) if args.source.isdecimal() else args.source
    backend = cv2.CAP_DSHOW if isinstance(source, int) else cv2.CAP_ANY
    cap = cv2.VideoCapture(source, backend)
    if not cap.isOpened():
        raise SystemExit(f"Could not open {source_label(source)}. Check the source and connection.")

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
            if args.rotate:
                rotation = {
                    90: cv2.ROTATE_90_CLOCKWISE,
                    180: cv2.ROTATE_180,
                    270: cv2.ROTATE_90_COUNTERCLOCKWISE,
                }[args.rotate]
                frame = cv2.rotate(frame, rotation)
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

