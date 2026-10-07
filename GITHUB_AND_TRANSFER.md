# Put the project on GitHub and continue on the camera computer

This project folder is the portable source package. It does not contain PTZOptics camera software, camera credentials, a serial number, Python itself, or the `.venv` environment. Those are handled on each PC. Keep the GitHub repository **private** while setting it up.

## Before upload: check the project folder

The project root is:

```text
C:\Users\Jozef\.codex\.chatgpt-projects\g-p-6ac4f2557c30819180a7a3268534fc84
```

The important files are `README.md`, `GITHUB_AND_TRANSFER.md`, `requirements.txt`, `pyproject.toml`, `.gitignore`, `camera_config.example.toml`, and `SRC\ptz_tracker\`.

The `.gitignore` excludes `.venv`, local config, credentials, logs, captured video, and downloaded models. Never add passwords, API keys, or camera serial numbers to the repository. The sample config has the known camera IP and control is disabled; edit the local copy as needed without committing it.

## First computer: add the prepared files to the existing GitHub repository

The repository already has a `main` branch plus starter README files under `DOCS` and `SRC`. Clone it first, then copy in the prepared files while preserving its root README:

```powershell
$sourceProject = "$HOME\.codex\.chatgpt-projects\g-p-6ac4f2557c30819180a7a3268534fc84"
$githubProject = "$HOME\Documents\PTZOptics-Facial-Tracking"
Copy-Item -Path "$sourceProject\.gitignore", "$sourceProject\requirements.txt", "$sourceProject\pyproject.toml", "$sourceProject\camera_config.example.toml", "$sourceProject\GITHUB_AND_TRANSFER.md" -Destination $githubProject -Force
Copy-Item -Path "$sourceProject\README.md" -Destination "$githubProject\DOCS\SETUP_GUIDE.md" -Force
Copy-Item -Path "$sourceProject\src\ptz_tracker" -Destination "$githubProject\SRC" -Recurse -Force
Set-Location $githubProject
git status --short
```

Review the status. Confirm `.venv`, `camera_config.toml`, `.env`, serial-number files, logs, and captures are not listed. The root `README.md` is preserved; the detailed instructions are added as `DOCS/SETUP_GUIDE.md`.

When the changes look right, commit and push them:

```powershell
git add .
git status
git commit -m "Add Windows setup and safe camera discovery"
git push
```

GitHub may ask you to sign in through a browser. Never put a password or personal access token in the remote URL or a source file.

## Second computer: download and set up the project

1. Install Git for Windows and 64-bit Python 3.12.10. Python 3.12.10 has the Windows installer needed for this dependency set.
2. Open PowerShell and move to a folder where you want the project, for example:

```powershell
Set-Location "$HOME\Documents"
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git ptz-facial-tracker
Set-Location .\ptz-facial-tracker
```

3. Create a fresh environment and install the project:

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

4. Make a computer-specific local settings file:

```powershell
Copy-Item camera_config.example.toml camera_config.toml
```

`camera_config.toml` is intentionally local and ignored by Git. The current video and discovery commands take their settings as command-line options; the profile is a safe place to record local device choices while we extend the application.

5. Check installed libraries and video:

```powershell
python -c "import cv2, mediapipe, numpy, requests; print('OpenCV', cv2.__version__); print('MediaPipe', mediapipe.__version__); print('NumPy', numpy.__version__); print('Requests', requests.__version__)"
python -m ptz_tracker.video_test --source 0
```

Try `--source 1` or `--source 2` if a different capture device is connected. Press **Q** in the preview to close it.

## Continue camera discovery on the second computer

Connect that PC and the PTZOptics camera to the same network, then run:

```powershell
ping 10.1.10.192
python -m ptz_tracker.discover --host 10.1.10.192
```

Open `http://10.1.10.192` in a browser and check the exact model, firmware, and Control/Ports page. Do not send movement commands yet. This project has no PTZ movement implementation until model and protocol support are verified.

## Updating the repository later

After making a code or documentation change, review what will be shared before committing:

```powershell
git status
git diff --check
git diff
```

Then save and upload the reviewed changes:

```powershell
git add README.md GITHUB_AND_TRANSFER.md .gitignore camera_config.example.toml pyproject.toml requirements.txt SRC
git commit -m "Describe project setup and camera discovery"
git push
```

On the other computer, get the updates with:

```powershell
git pull
```

If dependencies change, activate that computer's `.venv` and rerun `python -m pip install -r requirements.txt`.
