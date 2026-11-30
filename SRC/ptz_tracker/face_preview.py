"""Preview a video source with MediaPipe face detection; PTZ movement is disabled."""

import argparse
import time
from urllib.parse import urlsplit

import cv2
import mediapipe as mp

from ptz_tracker.tracking import Face, FaceTracker, TrackingConfig


def source_label(source: int | str) -> str:
    """Describe a source without exposing local paths or URL credentials."""
    if isinstance(source, int):
        return f"camera index {source}"
    parsed = urlsplit(source)
    if parsed.scheme and parsed.hostname:
        return f"{parsed.scheme} stream (address and credentials hidden)"
    return "configured video source"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Camera index or stream URL")
    parser.add_argument("--rotate", type=int, choices=(0, 90, 180, 270), default=0,
                        help="Rotate preview clockwise without changing the camera")
    parser.add_argument("--confidence", type=float, default=0.6,
                        help="Minimum face detection confidence (0.0 to 1.0)")
    args = parser.parse_args()
    if not 0.0 <= args.confidence <= 1.0:
        parser.error("--confidence must be between 0.0 and 1.0")

    source = int(args.source) if args.source.isdecimal() else args.source
    backend = cv2.CAP_DSHOW if isinstance(source, int) else cv2.CAP_ANY
    cap = cv2.VideoCapture(source, backend)
    if not cap.isOpened():
        raise SystemExit(f"Could not open {source_label(source)}; check the source and connection.")

    rotations = {
        90: cv2.ROTATE_90_CLOCKWISE,
        180: cv2.ROTATE_180,
        270: cv2.ROTATE_90_COUNTERCLOCKWISE,
    }
    detector = mp.solutions.face_detection.FaceDetection(
        model_selection=0, min_detection_confidence=args.confidence
    )
    tracker = FaceTracker(TrackingConfig(minimum_confidence=args.confidence))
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
                frame = cv2.rotate(frame, rotations[args.rotate])

            height, width = frame.shape[:2]
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = detector.process(rgb)
            faces = []
            if results.detections:
                for detection in results.detections:
                    box = detection.location_data.relative_bounding_box
                    left = max(0.0, box.xmin)
                    top = max(0.0, box.ymin)
                    right = min(1.0, box.xmin + box.width)
                    bottom = min(1.0, box.ymin + box.height)
                    if right > left and bottom > top:
                        faces.append(Face(left, top, right - left, bottom - top, detection.score[0]))
            decision = tracker.update(faces)

            if decision.face:
                box = decision.face
                x1 = max(0, int(box.x * width))
                y1 = max(0, int(box.y * height))
                x2 = min(width - 1, int((box.x + box.width) * width))
                y2 = min(height - 1, int((box.y + box.height) * height))
                cv2.rectangle(frame, (x1, y1), (x2, y2), (40, 230, 80), 2)
                cv2.putText(frame, f"Target {box.confidence:.0%}", (x1, max(22, y1 - 8)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (40, 230, 80), 2, cv2.LINE_AA)

            instant = 1.0 / max(now - previous, 1e-6)
            fps = instant if fps == 0 else 0.9 * fps + 0.1 * instant
            previous = now
            cv2.putText(frame, f"Target: {'yes' if decision.has_target else 'no'}  |  {width}x{height}  |  {fps:.1f} FPS  |  Q to quit",
                        (16, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (40, 230, 80), 2, cv2.LINE_AA)
            cv2.imshow("Face tracking preview (PTZ movement disabled)", frame)
            if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
                break
    finally:
        detector.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

