ROBOWARE SILENT STARTUP SETUP

Copy these files into your existing Robotic_arm project folder, replacing:
  app.py
  game.html
  hand_tracking.py

Also add:
  supervisor.py
  RoboWare.vbs

Keep your existing venv folder and all other project files.

To start: double-click RoboWare.vbs (not the old START_ROBOWARE.bat).
Edge opens, while backend, camera tracking, and dashboard server run hidden.
After all 4 objects are delivered, the completion screen appears for 7 seconds,
then the hidden RoboWare processes stop automatically. Edge remains open on the
completion screen.

To stop early: close Edge and use Task Manager to end pythonw.exe if needed.
Do not start app.py or hand_tracking.py separately while this launcher is running.

This setup assumes the existing project uses port 5000 and port 8000 and that
Microsoft Edge is installed. It does not modify the robot's movement/tracking
logic in hand_tracking.py.
