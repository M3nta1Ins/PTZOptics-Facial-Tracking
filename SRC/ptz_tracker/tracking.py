"""Vendor-neutral face selection and bounded image-space tracking decisions.

This module only calculates where a target is in a video frame. It never sends
camera commands; protocol adapters must apply their own validated safety policy.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True, slots=True)
class Face:
    """A face box in normalized frame coordinates, with confidence in [0, 1]."""

    x: float
    y: float
    width: float
    height: float
    confidence: float

    def __post_init__(self) -> None:
        values = (self.x, self.y, self.width, self.height, self.confidence)
        if not all(isfinite(value) for value in values):
            raise ValueError("Face coordinates and confidence must be finite numbers")
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Face width and height must be positive")
        if self.x < 0 or self.y < 0 or self.x + self.width > 1 or self.y + self.height > 1:
            raise ValueError("Face box must fit inside normalized frame coordinates [0, 1]")
        if not 0 <= self.confidence <= 1:
            raise ValueError("Face confidence must be between 0 and 1")

    @property
    def center(self) -> tuple[float, float]:
        return self.x + self.width / 2, self.y + self.height / 2


@dataclass(frozen=True, slots=True)
class TrackingConfig:
    """Conservative image-space target selection and smoothing settings."""

    minimum_confidence: float = 0.6
    dead_zone: float = 0.08
    smoothing: float = 0.25

    def __post_init__(self) -> None:
        if not 0 <= self.minimum_confidence <= 1:
            raise ValueError("minimum_confidence must be between 0 and 1")
        if not 0 <= self.dead_zone < 0.5:
            raise ValueError("dead_zone must be at least 0 and less than 0.5")
        if not 0 < self.smoothing <= 1:
            raise ValueError("smoothing must be greater than 0 and at most 1")


@dataclass(frozen=True, slots=True)
class TrackingDecision:
    """Image-space error and selected face; errors are normalized to [-0.5, 0.5]."""

    face: Face | None
    horizontal_error: float
    vertical_error: float

    @property
    def has_target(self) -> bool:
        return self.face is not None


class FaceTracker:
    """Select a stable face and calculate a smoothed offset from frame center."""

    def __init__(self, config: TrackingConfig | None = None) -> None:
        self.config = config or TrackingConfig()
        self._previous_center: tuple[float, float] | None = None
        self._smoothed_error = (0.0, 0.0)

    def update(self, faces: list[Face] | tuple[Face, ...]) -> TrackingDecision:
        """Return a dead-zoned, smoothed target decision for the current frame."""
        eligible = [face for face in faces if face.confidence >= self.config.minimum_confidence]
        if not eligible:
            self.reset()
            return TrackingDecision(None, 0.0, 0.0)

        if self._previous_center is None:
            # Prefer the most central confident face on initial acquisition.
            face = min(eligible, key=lambda item: self._distance_squared(item.center, (0.5, 0.5)))
        else:
            face = min(eligible, key=lambda item: self._distance_squared(item.center, self._previous_center))

        center = face.center
        self._previous_center = center
        raw_x = self._dead_zone(center[0] - 0.5)
        raw_y = self._dead_zone(center[1] - 0.5)
        alpha = self.config.smoothing
        old_x, old_y = self._smoothed_error
        smoothed = (old_x + alpha * (raw_x - old_x), old_y + alpha * (raw_y - old_y))
        self._smoothed_error = smoothed
        return TrackingDecision(face, *smoothed)

    def reset(self) -> None:
        """Forget the prior target after loss, scene change, or source restart."""
        self._previous_center = None
        self._smoothed_error = (0.0, 0.0)

    def _dead_zone(self, error: float) -> float:
        if abs(error) <= self.config.dead_zone:
            return 0.0
        return error - self.config.dead_zone if error > 0 else error + self.config.dead_zone

    @staticmethod
    def _distance_squared(a: tuple[float, float], b: tuple[float, float]) -> float:
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

