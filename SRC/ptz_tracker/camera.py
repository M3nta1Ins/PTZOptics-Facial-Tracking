"""Camera adapter contracts and fail-closed movement policy.

The ONVIF adapter implements the asynchronous pan/tilt contract. Keeping this
interface separate from face tracking allows other verified protocols later.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Flag, auto
from typing import Protocol


class CameraFeature(Flag):
    """Features an adapter has positively confirmed for a specific camera."""

    NONE = 0
    VIDEO = auto()
    PAN_TILT = auto()
    ZOOM = auto()
    ABSOLUTE_POSITION = auto()
    STATUS = auto()


@dataclass(frozen=True, slots=True)
class CameraInfo:
    """Non-secret identity and positively confirmed adapter capabilities."""

    vendor: str
    model: str
    firmware: str
    features: CameraFeature = CameraFeature.NONE


class CameraAdapter(Protocol):
    """Minimal adapter API; implementations must fail closed on unknown features."""

    @property
    def info(self) -> CameraInfo:
        """Identity and positively confirmed capabilities discovered on connect."""

    async def move(self, horizontal: float, vertical: float, *, invert_pan: bool = False,
                   invert_tilt: bool = False) -> None:
        """Request normalized pan/tilt motion within the adapter's policy bounds."""

    async def stop(self) -> None:
        """Stop continuous motion; adapters must make repeated calls safe."""

    async def close(self) -> None:
        """Stop motion and release the protocol connection."""


@dataclass(frozen=True, slots=True)
class MotionPolicy:
    """Explicit gate for movement adapters; defaults to no motion."""

    enabled: bool = False
    max_speed: float = 0.15
    max_command_seconds: float = 0.4
    max_commands_per_second: float = 4.0

    def __post_init__(self) -> None:
        if not 0 < self.max_speed <= 0.25:
            raise ValueError("max_speed must be greater than 0 and at most 0.25")
        if not 0 < self.max_command_seconds <= 0.5:
            raise ValueError("max_command_seconds must be greater than 0 and at most 0.5")
        if not 0 < self.max_commands_per_second <= 5:
            raise ValueError("max_commands_per_second must be greater than 0 and at most 5")

    def require_enabled(self) -> None:
        """Raise unless movement was deliberately enabled by the local user."""
        if not self.enabled:
            raise PermissionError("Camera movement is disabled by the safe default policy")

