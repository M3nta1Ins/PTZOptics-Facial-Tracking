"""Shared live preview and optional ONVIF face-follow controller."""

from __future__ import annotations

import asyncio
import threading
import time
from dataclasses import dataclass
from typing import Callable

import cv2
import mediapipe as mp

from ptz_tracker.camera import MotionPolicy
from ptz_tracker.onvif_adapter import OnvifPTZ
from ptz_tracker.tracking import Face, FaceTracker, TrackingConfig, TrackingDecision


@dataclass(frozen=True, slots=True)
class LiveSettings:
    source: str = "0"
    confidence: float = 0.6
    dead_zone: float = 0.08
    smoothing: float = 0.25
    motion_enabled: bool = False
    camera_host: str = ""
    camera_port: int = 80
    camera_username: str = ""
    camera_password: str = ""
    invert_pan: bool = False
    invert_tilt: bool = False

    def __post_init__(self) -> None:
        TrackingConfig(self.confidence, self.dead_zone, self.smoothing)
        if not 1 <= self.camera_port <= 65535:
            raise ValueError("camera_port must be between 1 and 65535")
        if self.motion_enabled and (not self.camera_host or not self.camera_username or not self.camera_password):
            raise ValueError("motion requires a camera host, username, and locally entered password")


FrameHandler = Callable[[object, TrackingDecision], None]
StatusHandler = Callable[[str], None]


def _video_source(value: str) -> int | str:
    return int(value) if value.isdecimal() else value


async def run_live(settings: LiveSettings, stop_event: threading.Event,
                   on_frame: FrameHandler, on_status: StatusHandler) -> None:
    """Run capture and local face tracking; ONVIF motion is opt-in and bounded."""
    if settings.motion_enabled:
        # Validate host before handing it to the ONVIF library; reject URLs/userinfo.
        from ptz_tracker.discover import validate_host
        try:
            host = validate_host(settings.camera_host)
        except Exception as exc:
            raise ValueError(str(exc)) from None
        policy = MotionPolicy(enabled=True)
        adapter = await OnvifPTZ.connect(
            host, settings.camera_port, settings.camera_username, settings.camera_password, policy
        )
        on_status(f"ONVIF PTZ ready: {adapter.info.vendor} {adapter.info.model} / {adapter.info.firmware}")
    else:
        adapter = None
        on_status("Preview only — camera movement is disabled")

    source = _video_source(settings.source)
    backend = cv2.CAP_DSHOW if isinstance(source, int) and hasattr(cv2, "CAP_DSHOW") else cv2.CAP_ANY
    capture = await asyncio.to_thread(cv2.VideoCapture, source, backend)
    if not capture.isOpened():
        capture.release()
        if adapter:
            await adapter.close()
        raise RuntimeError("Could not open video source; check the local camera or stream settings")

    detector = None
    tracker = FaceTracker(TrackingConfig(settings.confidence, settings.dead_zone, settings.smoothing))
    shared = {"decision": TrackingDecision(None, 0.0, 0.0), "last_frame": time.monotonic(),
              "last_sent": 0.0, "moving": False}

    async def control_loop() -> None:
        assert adapter is not None
        try:
            while not stop_event.is_set():
                await asyncio.sleep(1.0 / adapter.policy.max_commands_per_second)
                now = time.monotonic()
                decision = shared["decision"]
                stale = now - shared["last_frame"] > 0.45
                if stale or not decision.has_target:
                    if shared["moving"]:
                        await asyncio.wait_for(adapter.stop(), timeout=1.0)
                        shared["moving"] = False
                    continue
                if now - shared["last_sent"] < 1.0 / adapter.policy.max_commands_per_second:
                    continue
                await asyncio.wait_for(adapter.move(
                    decision.horizontal_error, decision.vertical_error,
                    invert_pan=settings.invert_pan, invert_tilt=settings.invert_tilt,
                ), timeout=1.0)
                shared["last_sent"] = now
                shared["moving"] = max(abs(decision.horizontal_error), abs(decision.vertical_error)) >= 0.015
        except Exception:
            stop_event.set()
            on_status("PTZ communication failed; trying an immediate stop")
            try:
                await asyncio.wait_for(adapter.stop(), timeout=1.0)
            except Exception:
                on_status("Immediate PTZ stop did not receive confirmation; movement timeout remains active")
            raise
        finally:
            # Stop-button must stop motion even if the video read is stalled.
            if shared["moving"]:
                try:
                    await asyncio.wait_for(adapter.stop(), timeout=1.0)
                except Exception:
                    on_status("Stop request did not complete; camera-side movement timeout remains active")
                shared["moving"] = False

    control_task = None
    previous = time.monotonic()
    fps = 0.0
    try:
        detector = mp.solutions.face_detection.FaceDetection(
            model_selection=0, min_detection_confidence=settings.confidence
        )
        control_task = asyncio.create_task(control_loop()) if adapter else None
        while not stop_event.is_set():
            if control_task and control_task.done():
                error = control_task.exception()
                if error is not None:
                    on_status("PTZ control failed; ending tracking after stop attempt")
                    stop_event.set()
                    break
            ok, frame = await asyncio.to_thread(capture.read)
            now = time.monotonic()
            if not ok:
                on_status("Video frame unavailable; stopping and sending PTZ stop")
                break
            shared["last_frame"] = now
            height, width = frame.shape[:2]
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = await asyncio.to_thread(detector.process, rgb)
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
            shared["decision"] = decision
            on_frame(frame, decision)
            instant = 1.0 / max(now - previous, 1e-6)
            fps = instant if fps == 0 else 0.9 * fps + 0.1 * instant
            previous = now
            await asyncio.sleep(0)
    except Exception:
        if adapter:
            on_status("Tracking or camera communication failed; stopping the camera")
        raise
    finally:
        stop_event.set()
        if control_task:
            control_task.cancel()
            try:
                await control_task
            except asyncio.CancelledError:
                pass
            except Exception:
                on_status("PTZ controller stopped after a communication error")
        try:
            if detector:
                detector.close()
        finally:
            capture.release()
            if adapter:
                try:
                    await adapter.close()
                except Exception:
                    # ONVIF motion includes a 0.4-second device-side command timeout.
                    on_status("Stop request failed; last movement request is time-limited by the camera")
            cv2.destroyAllWindows()

    on_status(f"Stopped. Last measured video rate: {fps:.1f} FPS")

