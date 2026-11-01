"""Preview a video source with face detection. PTZ movement is disabled."""

import argparse
import time

import cv2
import mediapipe as mp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Camera number or video stream URL")
    parser.add_argument(
        "--rotate",
        type=int,
        choices=(0, 90, 180, 270),
        default=0,
        help="Rotate the preview clockwise without changing the camera",
    )
    parser.add_argument(
        "--confidence",
        type=float,
        default=0.6,
        help="Minimum face detection confidence from 0.0 to 1.0",
    )
    args = parser.parse_args()

    if not 0.0 <= args.confidence <= 1.0:
        parser.error("--confidence must be between 0.0 and 1.0")

    source = int(args.source) if args.source.isdecimal() else args.source
    backend = cv2.CAP_DSHOW if isinstance(source, int) else cv2.CAP_ANY
    cap = cv2.VideoCapture(source, backend)

    if not cap.isOpened():
        raise SystemExit(
            f"Could not open video source {args.source!r}; check the address and connection."
        )

    rotations = {
        90: cv2.ROTATE_90_CLOCKWISE,
        180: cv2.ROTATE_180,
        270: cv2.ROTATE_90_COUNTERCLOCKWISE,
    }

    detector = mp.solutions.face_detection.FaceDetection(
        model_selection=1,
        min_detection_confidence=args.confidence,
    )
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
            face_count = 0

            if results.detections:
                for detection in results.detections:
                    box = detection.location_data.relative_bounding_box
                    x1 = max(0, int(box.xmin * width))
                    y1 = max(0, int(box.ymin * height))
                    x2 = min(width - 1, int((box.xmin + box.width) * width))
                    y2 = min(height - 1, int((box.ymin + box.height) * height))
                    score = detection.score[0]

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (40, 230, 80), 2)
                    cv2.putText(
                        frame,
                        f"Face {score:.0%}",
                        (x1, max(22, y1 - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (40, 230, 80),
                        2,
                        cv2.LINE_AA,
                    )
                    face_count += 1

            instant_fps = 1.0 / max(now - previous, 1e-6)
            fps = instant_fps if fps == 0 else 0.9 * fps + 0.1 * instant_fps
            previous = now

            cv2.putText(
                frame,
                f"Faces: {face_count} | {width}x{height} | {fps:.1f} FPS | Q to quit",
                (16, 32),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (40, 230, 80),
                2,
                cv2.LINE_AA,
            )
            cv2.imshow("Face preview (PTZ movement disabled)", frame)

            if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
                break
    finally:
        detector.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()