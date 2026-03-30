# Gesture Controlled Robot Manipulator

A Python-based **gesture-controlled robotic arm system** that uses **computer vision** to detect hand gestures and control a robotic manipulator in real time.

This project combines:
- **Python**
- **OpenCV**
- **Gesture recognition**
- **Arduino / robotic arm control**
- **GUI support**

---

## Features

- Hand gesture detection using webcam
- Robotic arm control based on detected gestures
- Python GUI for interaction
- Real-time movement commands
- Easy-to-run modular code

---

## Project Structure

```bash
Gesture-Controlled-Robot-Manipulator/
│
├── arm.py                 # Main robotic arm control script
├── gui.py                 # GUI for the project
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── Project/               # Additional project files (if any)
└── .gitignore
````

---

## Requirements

Before running the project, make sure you have:

* **Python 3.9+** (recommended)
* **Webcam**
* **Arduino / robotic arm hardware** (if using physical control)
* **USB connection / serial communication**
* **Windows / Linux / macOS**

---

## Setup Instructions

## 1) Clone the Repository

```bash
git clone https://github.com/ghosh-t04/Gesture-Controlled-Robot-Manipulator.git
cd Gesture-Controlled-Robot-Manipulator
```

---

## 2) Create a Virtual Environment

It is recommended to run this project inside a **virtual environment**.

### On Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### On macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, your terminal should show something like:

```bash
(venv)
```

---

## 3) Install Required Packages

Once the virtual environment is activated, install all dependencies:

```bash
pip install -r requirements.txt
```

---

## How to Run

### Run the main robotic arm control script:

```bash
python arm.py
```

---

### Run the GUI (if required):

```bash
python gui.py
```

---

## Workflow

1. Activate the **virtual environment**
2. Install dependencies using **requirements.txt**
3. Run **arm.py**
4. Webcam captures hand gestures
5. Gesture is processed and mapped to robotic arm movement
6. Commands are sent to the manipulator / controller

---

## Gesture Control Logic

The system works by:

* Capturing hand movement using a webcam
* Processing frames using computer vision
* Identifying gesture patterns
* Mapping gestures to robotic arm actions
* Executing movement through connected hardware

Example actions may include:

* Move Left
* Move Right
* Pick
* Drop
* Rotate
* Stop

---

## 🛠️ Technologies Used

* **Python**
* **OpenCV**
* **Computer Vision**
* **Arduino**
* **Serial Communication**
* **Tkinter / GUI (if used in gui.py)**

---

## 📷 Output

The program may display:

* Webcam feed
* Gesture detection window
* Control interface
* Movement output / robotic response

---

## Important Notes

* Always activate the **virtual environment** before running the project.
* Make sure all dependencies are installed using:

```bash
pip install -r requirements.txt
```

* If you are using a **robotic arm / Arduino**, ensure:

  * the board is connected properly
  * the correct COM port is configured
  * serial communication settings match your code

* If the webcam is not detected, check:

  * camera permissions
  * whether another application is using the webcam

---

## Common Errors

### 1. `ModuleNotFoundError`

**Cause:** Dependencies not installed

**Fix:**

```bash
pip install -r requirements.txt
```

---

### 2. Webcam not opening

**Cause:** Camera unavailable / in use

**Fix:**

* Close other apps using camera
* Check webcam permissions

---

### 3. Serial / Arduino connection issue

**Cause:** Wrong COM port or hardware not connected

**Fix:**

* Verify COM port in code
* Reconnect Arduino
* Check cable and drivers




