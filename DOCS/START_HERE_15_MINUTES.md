# Your first 15-minute test

This is a beginner-friendly preview test for the **broadcast PC**. The laptop used for this project is not connected to the camera network, so run these steps at the broadcast PC. This first check does **not** move the PTZ camera.

## Before the 15 minutes

- Ask the broadcast supervisor or a trusted adult to be with you for this first check. Any physical camera movement test must be planned and operated by a responsible adult broadcast supervisor; this checklist does not move the camera.
- On the project laptop, open this project's folder in File Explorer, then open `dist`, then `PTZFacialTracker`:

  ```text
  dist\PTZFacialTracker
  ```

- Copy the **whole `PTZFacialTracker` folder** to a USB drive or approved shared folder, then copy that whole folder onto the broadcast PC. Do not copy only `PTZFacialTracker.exe`. The folder is about 621 MB.
- Connect the camera's video output to the capture device the broadcast PC normally uses. Close OBS or any other program that may already be using that input.

## Minutes 0–3: Open the app

1. On the broadcast PC, open the copied `PTZFacialTracker` folder.
2. Double-click `PTZFacialTracker.exe`.
3. Leave **Enable camera pan/tilt tracking** unchecked. Do not enter camera credentials for this preview test.

If Windows shows an unknown-publisher or security warning, stop and ask the broadcast supervisor or IT staff to verify the app. Do not turn off Windows security or bypass the warning.

## Minutes 3–8: Check the video picture

1. Leave **Video source** set to `0` and click **Start preview**.
2. A live picture should appear in the app. Wait a few seconds.
3. If there is no picture, click **Stop**, change **Video source** to `1`, and try again. If needed, repeat with `2`.
4. If none show video, stop here. Check that the capture device is plugged in and not being used by another app.

## Minutes 8–12: Check face detection

1. With the preview working, have a willing person stand in view with their face lit and unobstructed.
2. Look for a green box around the face and `Target: yes` on the video.
3. If there is no box, improve the lighting and camera framing, then try again. Do not enable camera movement to troubleshoot face detection.

## Minutes 12–15: Stop and report

Click **Stop**. Tell the project helper:

- Did the app open?
- Which video source number worked (`0`, `1`, or `2`)?
- Did the live picture appear?
- Did a green face box and `Target: yes` appear?
- What exact error message appeared, if any?

Do not send a camera password, private network address, or a picture of the room.

## About moving the camera

This first test is preview-only. The current movement adapter supports only cameras that expose compatible ONVIF pan/tilt controls; it does not work with every PTZ camera. Do not turn movement on. A responsible adult broadcast supervisor must plan and operate any physical movement test at the broadcast PC, after checking the camera model, ONVIF setup, clear movement area, and physical stop control. The laptop used for this chat cannot reach or verify that camera.

