"""Tk desktop launcher for preview and optional ONVIF pan/tilt tracking."""

from __future__ import annotations

import asyncio
import base64
import queue
import threading
import tkinter as tk
from tkinter import messagebox, ttk

import cv2

from ptz_tracker.live import LiveSettings, run_live


class TrackerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("PTZ Facial Tracker")
        root.geometry("900x700")
        root.minsize(720, 540)
        self.events: queue.Queue[tuple[str, object]] = queue.Queue(maxsize=2)
        self.stop_event = threading.Event()
        self.worker: threading.Thread | None = None
        self.photo = None

        panel = ttk.Frame(root, padding=12)
        panel.pack(fill="both", expand=True)
        panel.columnconfigure(1, weight=1)
        panel.rowconfigure(8, weight=1)

        self.source = self._entry(panel, "Video source (0, 1, or stream URL)", "0", 0)
        self.host = self._entry(panel, "ONVIF camera host", "", 1)
        self.port = self._entry(panel, "ONVIF port", "80", 2)
        self.username = self._entry(panel, "Camera username", "", 3)
        self.password = self._entry(panel, "Camera password (memory only)", "", 4, show="•")
        self.motion = tk.BooleanVar(value=False)
        ttk.Checkbutton(panel, text="Enable pan/tilt (adult supervisor only)", variable=self.motion).grid(
            row=5, column=0, columnspan=2, sticky="w", pady=8
        )
        inversion = ttk.Frame(panel)
        inversion.grid(row=6, column=0, columnspan=2, sticky="w", pady=(0, 8))
        self.invert_pan = tk.BooleanVar(value=False)
        self.invert_tilt = tk.BooleanVar(value=False)
        ttk.Checkbutton(inversion, text="Invert pan", variable=self.invert_pan).pack(side="left")
        ttk.Checkbutton(inversion, text="Invert tilt", variable=self.invert_tilt).pack(side="left", padx=16)

        buttons = ttk.Frame(panel)
        buttons.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        self.start_button = ttk.Button(buttons, text="Start preview", command=self.start)
        self.start_button.pack(side="left")
        self.stop_button = ttk.Button(buttons, text="Stop", command=self.stop, state="disabled")
        self.stop_button.pack(side="left", padx=8)
        self.status = tk.StringVar(value="Ready. Camera movement is disabled until you enable it.")
        ttk.Label(panel, textvariable=self.status, wraplength=850).grid(
            row=9, column=0, columnspan=2, sticky="w", pady=6
        )
        self.preview = ttk.Label(panel, anchor="center", text="Preview appears here")
        self.preview.grid(row=8, column=0, columnspan=2, sticky="nsew")
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(40, self.poll)

    @staticmethod
    def _entry(parent, label: str, initial: str, row: int, *, show: str | None = None) -> ttk.Entry:
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=(0, 12), pady=3)
        field = ttk.Entry(parent, show=show)
        field.insert(0, initial)
        field.grid(row=row, column=1, sticky="ew", pady=3)
        return field

    def _status(self, message: str) -> None:
        self._put_event(("status", message))

    def _put_event(self, event: tuple[str, object]) -> None:
        try:
            self.events.put_nowait(event)
        except queue.Full:
            try:
                self.events.get_nowait()
            except queue.Empty:
                pass
            try:
                self.events.put_nowait(event)
            except queue.Full:
                pass

    def start(self) -> None:
        if self.worker and self.worker.is_alive():
            return
        motion_enabled = self.motion.get()
        if motion_enabled and not messagebox.askyesno(
            "Confirm camera movement",
            "Only a responsible adult broadcast supervisor should operate camera movement. Check the camera instructions, clear the area, and keep the physical stop control ready. Continue?",
        ):
            return
        try:
            settings = LiveSettings(
                source=self.source.get().strip(),
                motion_enabled=motion_enabled,
                camera_host=self.host.get().strip(),
                camera_port=int(self.port.get().strip()),
                camera_username=self.username.get().strip(),
                camera_password=self.password.get(),
                invert_pan=self.invert_pan.get(),
                invert_tilt=self.invert_tilt.get(),
            )
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid settings", str(exc))
            return

        self.stop_event = threading.Event()
        self.start_button.configure(state="disabled", text="Running")
        self.stop_button.configure(state="normal")

        def on_frame(frame, decision) -> None:
            rendered = frame.copy()
            if decision.face:
                height, width = rendered.shape[:2]
                face = decision.face
                cv2.rectangle(rendered, (int(face.x * width), int(face.y * height)),
                              (int((face.x + face.width) * width), int((face.y + face.height) * height)),
                              (40, 230, 80), 2)
            cv2.putText(rendered, f"Target: {'yes' if decision.has_target else 'no'}",
                        (16, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 230, 80), 2, cv2.LINE_AA)
            height, width = rendered.shape[:2]
            scale = min(1.0, 840 / width, 500 / height)
            if scale < 1.0:
                rendered = cv2.resize(rendered, (int(width * scale), int(height * scale)))
            ok, encoded = cv2.imencode(".png", rendered)
            if ok:
                self._put_event(("frame", base64.b64encode(encoded).decode("ascii")))

        def worker_main() -> None:
            try:
                asyncio.run(run_live(settings, self.stop_event, on_frame, self._status))
            except Exception as exc:
                self._status(f"Stopped after {type(exc).__name__}; check local camera settings")
            finally:
                self._status("__finished__")

        self.worker = threading.Thread(target=worker_main, name="ptz-tracker", daemon=True)
        self.worker.start()

    def stop(self) -> None:
        self.stop_event.set()
        self.status.set("Stopping video and sending PTZ stop…")

    def poll(self) -> None:
        latest_frame = None
        while True:
            try:
                kind, value = self.events.get_nowait()
            except queue.Empty:
                break
            if kind == "frame":
                latest_frame = value
            elif kind == "status" and value == "__finished__":
                self.start_button.configure(state="normal", text="Start preview")
                self.stop_button.configure(state="disabled")
                self.password.delete(0, "end")
            elif kind == "status":
                self.status.set(str(value))
        if latest_frame:
            self.photo = tk.PhotoImage(data=latest_frame)
            self.preview.configure(image=self.photo, text="")
        self.root.after(40, self.poll)

    def close(self) -> None:
        self.stop_event.set()
        self.root.after(200, self._close_when_stopped)

    def _close_when_stopped(self) -> None:
        if self.worker and self.worker.is_alive():
            self.root.after(200, self._close_when_stopped)
        else:
            self.root.destroy()


def main() -> None:
    root = tk.Tk()
    TrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

