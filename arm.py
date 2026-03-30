import cv2
import mediapipe as mp
import serial
import time

# === Setup Arduino Serial ===
arduino = serial.Serial('COM3', 9600, timeout=1)  # Change COM port if needed
time.sleep(2)

# === Mediapipe Hands ===
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# === Cooldown setup ===
cooldown = {
    'servo1': 1,
    'servo2': 1,
    'servo3': 1,
    'servo4': 1
}
last_sent = {k: 0 for k in cooldown}

# === Helper functions ===
def count_fingers(hand_landmarks):
    fingers = 0
    # Thumb
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers += 1
    # Other fingers
    finger_tips = [8, 12, 16, 20]
    for tip in finger_tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers += 1
    return fingers

def is_palm_facing(hand_landmarks):
    wrist_z = hand_landmarks.landmark[0].z
    middle_mcp_z = hand_landmarks.landmark[9].z
    return middle_mcp_z < wrist_z  # True = palm facing camera

def send_command(servo, angle):
    now = time.time()
    if now - last_sent[servo] > cooldown[servo]:
        arduino.write(f"{servo}={angle}\n".encode())
        last_sent[servo] = now
        print(f"Sent: {servo}={angle}")

# === Main Loop ===
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            fingers = count_fingers(hand_landmarks)
            palm = is_palm_facing(hand_landmarks)

            # === Gesture → Servo Mapping ===
            # === Gesture → Servo Mapping ===
            if fingers == 0:  # Fist
                send_command("servo4", 120)  # Gripper close

            elif fingers == 5:  # Open hand
                send_command("servo4", 0)    # Gripper open

            elif fingers == 1:  # Arm up
                send_command("servo3", 150)

            elif fingers == 2:  # Arm down
                send_command("servo3", 30)

            elif fingers == 3:  # Base rotate right
                send_command("servo1", 180)

            elif fingers == 4:  # Base rotate left
                send_command("servo1", 0)

            # Draw landmarks
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Gesture Control", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
arduino.close()
cv2.destroyAllWindows()
