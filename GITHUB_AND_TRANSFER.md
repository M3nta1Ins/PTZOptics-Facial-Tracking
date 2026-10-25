# Move the project between computers

GitHub can transfer the project source and documentation between computers. Each computer needs its own Python installation and its own .venv. The repository does not store Python, installed packages, camera passwords, or computer-specific camera settings.

## On the computer with the latest project files

1. Open GitHub Desktop and select PTZOptics-Facial-Tracking.
2. Review the changed files before committing. The .venv folder, local camera_config.toml, credentials, logs, and captured video should not appear as changes.
3. Enter a short summary, commit the changes, then click Push origin.
4. Wait for the push to finish before setting up the other computer.

If the repository is private, the account on the other computer must have access to it.

## On the other Windows computer

### Option A: GitHub Desktop

1. Install GitHub Desktop and Python 3.12 for 64-bit Windows.
2. Sign in to the GitHub account that can access this repository.
3. In GitHub Desktop, choose **File > Clone repository**.
4. Select PTZOptics-Facial-Tracking and choose a local folder, then click **Clone**.
5. In GitHub Desktop, choose **Repository > Open in PowerShell** or open PowerShell and move into the cloned folder.

### Option B: PowerShell

Install Git for Windows and Python 3.12 first. Then run:

~~~powershell
Set-Location $HOME/Documents
git clone https://github.com/M3nta1Ins/PTZOptics-Facial-Tracking.git
Set-Location ./PTZOptics-Facial-Tracking
~~~

GitHub may ask you to authenticate to clone this private repository.

## Create the Python environment

Run these commands from the repository folder in PowerShell:

~~~powershell
py -3.12 --version
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./.venv/Scripts/Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
~~~

The execution policy change applies only to that PowerShell window. In a later window, return to the project folder and activate the environment again:

~~~powershell
Set-Location ./PTZOptics-Facial-Tracking
./.venv/Scripts/Activate.ps1
~~~

## Check the local camera inputs

Connect a webcam or capture device and try the preview:

~~~powershell
python -m ptz_tracker.video_test --source 0
~~~

Try source 1 or 2 if needed. Press Q in the preview window to close it. This preview does not control camera movement.

To check a PTZOptics camera on the same local network, replace the reserved example address below with the camera's local address. Keep the real address in your local notes; do not add it to a public example or commit:

~~~powershell
python -m ptz_tracker.discover --host 192.0.2.10
~~~

This is a reachability probe only. It does not verify camera compatibility or send PTZ commands. Check the camera's own model, firmware, and protocol settings before planning any control feature.

## Keep local data private

- Never commit passwords, API keys, serial numbers, personal network addresses, or unredacted screenshots and logs.
- Keep computer-specific settings in camera_config.toml. Git ignores this local file.
- Do not copy .venv between computers. Recreate it with the steps above.
- Before every commit, review the changed files in GitHub Desktop and confirm that local settings, captures, and logs are absent.

See the root README.md for the project's current features and safety status.
