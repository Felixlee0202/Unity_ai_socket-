import cv2
import socket
import mediapipe as mp
import time

HOST = "127.0.0.1"
PORT = 6000

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Waiting for Unity client...")
conn, addr = server.accept()
print("Connected to:", addr)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

def classify_gesture(landmarks):

    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    middle_tip = landmarks[12]

    distance = ((thumb_tip.x - index_tip.x)**2 +
                (thumb_tip.y - index_tip.y)**2) ** 0.5

    if distance < 0.05:
        return "FIST"

    if index_tip.y < middle_tip.y:
        return "PEACE"

    return "OPEN_HAND"


cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()
    if not ret:
        continue

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    gesture = "NONE"

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]
        gesture = classify_gesture(hand.landmark)

        mp_draw.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

    message = gesture + "\n"

    try:
        conn.sendall(message.encode("utf-8"))
        print("Sent:", gesture)
    except:
        break

    cv2.putText(
        frame,
        gesture,
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Gesture Camera", frame)

    if cv2.waitKey(1) == 27:
        break

    time.sleep(0.1)

conn.close()
cap.release()
cv2.destroyAllWindows()