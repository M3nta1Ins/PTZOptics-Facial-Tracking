# Move the project between computers

Use this guide to get the project files onto another Windows computer. Each computer needs its own Python installation and its own .venv. GitHub transfers the source code and documentation; it does not transfer Python, installed packages, or camera access.

## First computer: send your latest changes

1. Open GitHub Desktop and select PTZOptics-Facial-Tracking.
2. Review the changed-file list. Do not commit .venv, passwords, API keys, camera serial numbers, private network addresses, camera notes, logs, screenshots, or recordings.
3. Enter a short summary and click **Commit to main**.
4. Click **Push origin** and wait for the upload to finish.

## Other computer: get a copy

1. Install GitHub Desktop and 64-bit Python 3.12.
2. Sign in to the GitHub account that can access the repository. If the repository is public, anyone can clone it; if private, GitHub requires permission.
3. In GitHub Desktop, choose **File > Clone repository**.
4. Select PTZOptics-Facial-Tracking, choose where to save it, and click **Clone**.
5. Open the cloned folder in PowerShell. Follow the installation steps in the root [README](README.md) to create a new .venv and install the listed packages.

## Get later updates

On the other computer, open the repository in GitHub Desktop and click **Fetch origin**, then **Pull origin** if updates are available. Review any local changes before syncing. Avoid pushing from an older copy until you have fetched and pulled the latest version.

## Keep computer-specific information local

The current tools do not need a camera settings file. Never commit passwords, API keys, serial numbers, private network addresses, camera screenshots, logs, or captured video. Do not copy a .venv from one computer to another; create a separate environment on each computer.

See the root README for the project's work-in-progress status, current features, and safety notes.
