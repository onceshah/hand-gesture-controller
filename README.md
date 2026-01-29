# Hand Gesture Controlled Desktop System

A real-time computer vision-based desktop control application that uses hand gestures captured via a webcam to perform system-level actions such as volume control, screenshots, and showing the desktop.

The system is designed with gesture mode locking and edge-triggered execution to ensure fast response, high accuracy, and zero accidental triggers.



## Features

- Real-time hand tracking using webcam
- Continuous gesture control for volume
- One-shot gestures for system action
- Standalone Windows executable (no Python required)



## Supported Gestures



☝️ Index Finger: Increase Volume 
✌️ Victory Sign: Decrease Volume 
✋ Open Palm: Take Screenshot
🤟 Rock Gesture (Thumb + Index + Pinky): Show Desktop




##  System Design Highlights

### Gesture Mode Locking
- Volume gestures run in continuous mode
- One-shot gestures (screenshot, show desktop) are disabled while volume control is active

### Edge-Triggered One-Shot Actions
- Screenshot and Show Desktop trigger only once per gesture
- Prevents repeated or missed actions

This design mirrors real-world gesture systems used in automotive and AR/VR interfaces.



##  Tech Stack

- Python 3.10
- OpenCV - Camera input and rendering
- MediaPipe - Hand landmark detection
- PyAutoGUI - System-level actions
- PyInstaller - Standalone executable packaging




## Project Structure

```
hand-gesture-controller/
|
|-- main.py                 # Main application loop
|-- hand_tracker.py         # MediaPipe hand detection
|-- gesture_logic.py        # Gesture rules & finger states
|-- action_controller.py   # System actions (volume, screenshot)
|--README.md
```



## How to Run (Source Code)

```bash
py -3.10 main.py
```

Press **Q** to exit.

---

##  Windows Executable

The application can be packaged as a standalone Windows executable using PyInstaller.

```bash
py -3.10 -m PyInstaller --clean --noconsole --collect-all mediapipe --collect-all cv2 main.py
```

The executable will be generated inside:

```
dist/main/main.exe
```

The executable runs without requiring Python or any libraries on the target system.

---

##  Notes & Limitations

- Windows 10/11 (64-bit) only
- Webcam required
- macOS/Linux builds require separate packaging

---

## Author

Vansh Shah  
B.Tech CSE (AI & ML)  
Hand Gesture Controlled Desktop System
