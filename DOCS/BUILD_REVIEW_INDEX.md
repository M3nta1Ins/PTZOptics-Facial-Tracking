# Build review bundle

This bundle contains the application source and the practical information needed to install, run, package, and continue the project. Windows is the first target. macOS is a later build target that must be built and validated on a Mac.

## Contents

- `README.md` — product status, compatibility boundaries, general setup and run commands.
- `pyproject.toml` — install metadata and command entry points for the CLI and desktop UI.
- `build_windows_app.ps1` — creates the Windows desktop app folder with PyInstaller.
- `GITHUB_AND_TRANSFER.md` — instructions for reviewing and pushing changes to the existing repository.
- `requirements.txt` — pinned direct dependencies for fresh environments.
- `requirements-windows-py312.lock` — full Windows/Python 3.12 dependency snapshot for reproducible broadcast-PC installation.
- `requirements-windows-build-py312.lock` — pinned Windows/Python 3.12 packaging tools for the standalone app build.
- `SRC/ptz_tracker/` — tracking, ONVIF controller, PowerShell runner, and Tk desktop app source.
- `camera_config.example.toml` — safe documentation-only settings example.
- `DOCS/WINDOWS_BROADCAST_PC.md` — step-by-step installation and supervised commissioning.
- `DOCS/START_HERE_15_MINUTES.md` — beginner preview checklist for the separate broadcast PC.
- `DOCS/COMPATIBILITY.md` — supported paths, limitations, and adapter release gates.
- `DOCS/MACOS_ROADMAP.md` — later Mac-specific packaging work.
- `DOCS/FINDINGS.md` — public-safe record of run results.
- `DOCS/THIRD_PARTY_NOTICES.md` — third-party license inventory and bundling notes.
- `DOCS/THIRD_PARTY_LICENSES.txt` — full license and notice texts collected from the pinned Windows runtime dependencies and bundled Python/Tcl runtime.

## Current application entry points

- `ptz-tracker-run` — PowerShell-friendly CLI; preview-only unless `--enable-motion` is explicitly requested.
- `ptz-tracker-app` — desktop UI; motion checkbox is off by default and prompts before PTZ use.
- `ptz-tracker-video` — capture-only preview.
- `ptz-tracker-faces` — face-detection preview without movement.
- `ptz-tracker-discover` — read-only network checks.

The desktop UI is a Python/Tk application and the included script builds an unsigned Windows `.exe` folder. The validated bundle measured 620.6 MB before the documentation and full notice file were added. PyInstaller bundles code for distribution but does not protect Python code from inspection or decompilation. A native installer and a separate macOS `.app` package remain future packaging tasks. The project has no chosen license for its own source; readers should not assume permission to reuse it. The Windows preview includes the third-party license files collected from the pinned build environment.

## Build and run on Windows

From the root after installing Python 3.12:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-windows-py312.lock
.\.venv\Scripts\python.exe -m pip install --no-build-isolation --no-deps -e .
.\.venv\Scripts\ptz-tracker-app.exe
```

For the preview-only broadcast PC steps, follow `DOCS/WINDOWS_BROADCAST_PC.md`. Any physical camera movement test must be operated by a responsible adult broadcast supervisor. This package does not contain or save the camera password.

