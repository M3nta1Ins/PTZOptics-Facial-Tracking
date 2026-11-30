"""Fail-closed ONVIF PTZ adapter using only discovered continuous-move limits."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from math import isfinite

from ptz_tracker.camera import CameraFeature, CameraInfo, MotionPolicy


@dataclass(frozen=True, slots=True)
class VelocityRange:
    uri: str
    x_min: float
    x_max: float
    y_min: float
    y_max: float


class OnvifPTZ:
    """ONVIF client that exposes pan/tilt only after camera-side capability checks."""

    def __init__(self, camera, media, ptz, profile, velocity_range: VelocityRange,
                 info: CameraInfo, policy: MotionPolicy) -> None:
        self._camera = camera
        self._media = media
        self._ptz = ptz
        self._profile = profile
        self.velocity_range = velocity_range
        self.info = info
        self.policy = policy
        self._closed = False

    @classmethod
    async def connect(cls, host: str, port: int, username: str, password: str,
                      policy: MotionPolicy) -> "OnvifPTZ":
        """Connect read-only first; never issue movement during discovery."""
        policy.require_enabled()
        try:
            from onvif import ONVIFCamera
        except ImportError as exc:
            raise RuntimeError("ONVIF support is missing; reinstall project dependencies from requirements.txt") from exc

        camera = ONVIFCamera(host, port, username, password, encrypt=True,
                             no_cache=True, nat_override=True)
        try:
            await asyncio.wait_for(camera.update_xaddrs(), timeout=6.0)
            device_info = await asyncio.wait_for(camera.devicemgmt.GetDeviceInformation(), timeout=4.0)
            media = await asyncio.wait_for(camera.create_media_service(), timeout=4.0)
            ptz = await asyncio.wait_for(camera.create_ptz_service(), timeout=4.0)
            profiles = await asyncio.wait_for(media.GetProfiles(), timeout=4.0)
            if not profiles:
                raise RuntimeError("Camera returned no ONVIF media profiles")

            selected = None
            selected_range = None
            for profile in profiles:
                configuration = getattr(profile, "PTZConfiguration", None)
                token = getattr(configuration, "token", None) if configuration else None
                if not token:
                    continue
                request = ptz.create_type("GetConfigurationOptions")
                request.ConfigurationToken = token
                options = await asyncio.wait_for(ptz.GetConfigurationOptions(request), timeout=4.0)
                spaces = getattr(getattr(options, "Spaces", None), "ContinuousPanTiltVelocitySpace", None) or []
                for space in spaces:
                    x_range = getattr(space, "XRange", None)
                    y_range = getattr(space, "YRange", None)
                    if not x_range or not y_range:
                        continue
                    try:
                        values = (float(x_range.Min), float(x_range.Max),
                                  float(y_range.Min), float(y_range.Max))
                    except (TypeError, ValueError):
                        continue
                    if not all(isfinite(value) for value in values):
                        continue
                    x_min, x_max, y_min, y_max = values
                    if x_min < 0 < x_max and y_min < 0 < y_max:
                        selected = profile
                        selected_range = VelocityRange(str(space.URI), *values)
                        break
                if selected is not None:
                    break
            if selected is None or selected_range is None:
                raise RuntimeError("Camera did not advertise bidirectional ONVIF pan and tilt")

            info = CameraInfo(
                vendor=str(getattr(device_info, "Manufacturer", "Unknown")),
                model=str(getattr(device_info, "Model", "Unknown")),
                firmware=str(getattr(device_info, "FirmwareVersion", "Unknown")),
                features=CameraFeature.VIDEO | CameraFeature.PAN_TILT,
            )
            return cls(camera, media, ptz, selected, selected_range, info, policy)
        except Exception:
            await camera.close()
            raise

    def _bounded_velocity(self, value: float, lower: float, upper: float) -> float:
        if not isfinite(value):
            raise ValueError("PTZ velocity must be finite")
        limit = self.policy.max_speed
        value = max(-limit, min(limit, value))
        # Keep speed at no more than the configured fraction of the advertised range.
        return value * (upper if value >= 0 else -lower)

    async def move(self, horizontal: float, vertical: float, *, invert_pan: bool = False,
                   invert_tilt: bool = False) -> None:
        """Send one bounded, short-lived pan/tilt request; zoom is always omitted."""
        self.policy.require_enabled()
        if self._closed:
            raise RuntimeError("Camera adapter is closed")
        if not -0.5 <= horizontal <= 0.5 or not -0.5 <= vertical <= 0.5:
            raise ValueError("Tracking errors must be normalized to [-0.5, 0.5]")
        x = -horizontal if invert_pan else horizontal
        y = -vertical if invert_tilt else vertical
        # Small image error gives proportionally small velocity; dead zone is handled upstream.
        gain = 0.75
        x *= gain
        y *= gain
        if abs(x) < 0.015 and abs(y) < 0.015:
            await self.stop()
            return

        request = self._ptz.create_type("ContinuousMove")
        request.ProfileToken = self._profile.token
        schema_ns = "{http://www.onvif.org/ver10/schema}"
        velocity = self._ptz.zeep_client.get_type(f"{schema_ns}PTZSpeed")()
        vector = self._ptz.zeep_client.get_type(f"{schema_ns}Vector2D")()
        vector.space = self.velocity_range.uri
        vector.x = self._bounded_velocity(x, self.velocity_range.x_min, self.velocity_range.x_max)
        vector.y = self._bounded_velocity(y, self.velocity_range.y_min, self.velocity_range.y_max)
        velocity.PanTilt = vector
        request.Velocity = velocity
        request.Timeout = f"PT{self.policy.max_command_seconds:.3f}S"
        await asyncio.wait_for(self._ptz.ContinuousMove(request), timeout=0.8)

    async def stop(self) -> None:
        """Stop pan/tilt only; leave any independent zoom operation untouched."""
        if self._closed:
            return
        request = self._ptz.create_type("Stop")
        request.ProfileToken = self._profile.token
        request.PanTilt = True
        request.Zoom = False
        await asyncio.wait_for(self._ptz.Stop(request), timeout=0.8)

    async def close(self) -> None:
        if self._closed:
            return
        try:
            await self.stop()
        finally:
            self._closed = True
            await self._camera.close()

