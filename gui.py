import tkinter as tk
import serial
import time
import threading

# === Arduino setup ===
arduino = serial.Serial('COM3', 9600, timeout=1)  # change COM port if needed
time.sleep(2)

# Servo positions
servo_positions = {"servo1": 90, "servo2": 150, "servo3": 90, "servo4": 90}
sequence = []  # recorded sequence
recording = False  # flag for recording

def send_servo(servo, angle):
    """Send angle to Arduino"""
    angle = max(0, min(180, int(angle)))
    servo_positions[servo] = angle
    arduino.write(f"{servo}={angle}\n".encode())

# === Slider Callbacks ===
def update_servo1(val): send_servo("servo1", val)
def update_servo2(val): send_servo("servo2", val)
def update_servo3(val): send_servo("servo3", val)
def update_servo4(val): send_servo("servo4", val)

# === Recording Thread ===
def record_sequence():
    global recording
    sequence.clear()
    print("Recording started...")
    while recording:
        sequence.append(servo_positions.copy())
        time.sleep(0.05)  # record every 50ms
    print(f"Recording stopped. {len(sequence)} positions recorded.")

def start_recording():
    global recording
    if not recording:
        recording = True
        threading.Thread(target=record_sequence, daemon=True).start()

def stop_recording():
    global recording
    recording = False

# === Playback ===
def play_sequence(loop=False, back_and_forth=True):
    if not sequence:
        print("No sequence recorded yet.")
        return
    
    def playback():
        try:
            while True:
                # Forward pass
                for pos in sequence:
                    for servo, angle in pos.items():
                        arduino.write(f"{servo}={angle}\n".encode())
                    time.sleep(0.05)

                # Backward pass if enabled
                if back_and_forth:
                    for pos in reversed(sequence):
                        for servo, angle in pos.items():
                            arduino.write(f"{servo}={angle}\n".encode())
                        time.sleep(0.05)

                if not loop:
                    break
            print("Sequence playback complete!")
        except KeyboardInterrupt:
            print("Playback stopped.")
    
    threading.Thread(target=playback, daemon=True).start()

# === Tkinter GUI ===
root = tk.Tk()
root.title("Robotic Arm Sequence Recorder")

# Sliders
tk.Label(root, text="Gripper (Servo1)").pack()
s1 = tk.Scale(root, from_=0, to=180, orient=tk.HORIZONTAL, command=update_servo1)
s1.set(90); s1.pack()

tk.Label(root, text="Up/Down (Servo2)").pack()
s2 = tk.Scale(root, from_=0, to=180, orient=tk.HORIZONTAL, command=update_servo2)
s2.set(120); s2.pack()

tk.Label(root, text="Forward/Back (Servo3)").pack()
s3 = tk.Scale(root, from_=0, to=180, orient=tk.HORIZONTAL, command=update_servo3)
s3.set(90); s3.pack()

tk.Label(root, text="Base Rotation (Servo4)").pack()
s4 = tk.Scale(root, from_=0, to=180, orient=tk.HORIZONTAL, command=update_servo4)
s4.set(90); s4.pack()

# Buttons
tk.Button(root, text="Start Recording", command=start_recording).pack(pady=5)
tk.Button(root, text="Stop Recording", command=stop_recording).pack(pady=5)
tk.Button(root, text="Play Sequence Once", command=lambda: play_sequence(loop=False, back_and_forth=False)).pack(pady=5)
tk.Button(root, text="Loop Sequence (Back-and-Forth)", command=lambda: play_sequence(loop=True, back_and_forth=True)).pack(pady=5)

root.mainloop()
