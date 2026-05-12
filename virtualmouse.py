import cv2
import mediapipe as mp
import pyautogui
import math

# screeb size
screen_w, screen_h = pyautogui.size()

# camera
cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
draw = mp.solutions.drawing_utils

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = hands.process(rgb_frame)

    if output.multi_hand_landmarks:
        for hand in output.multi_hand_landmarks:
            draw.draw_landmarks(frame, hand)

            landmarks = hand.landmark

            index_x = int(landmarks[8].x * w)
            index_y = int(landmarks[8].y * h)

            middle_x = int(landmarks[12].x * w)
            middle_y = int(landmarks[12].y * h)

            screen_x = screen_w * landmarks[8].x
            screen_y = screen_h * landmarks[8].y

            pyautogui.moveTo(screen_x, screen_y)

            thumb_x = int(landmarks[4].x * w)
            thumb_y = int(landmarks[4].y * h)

            if abs(index_x - thumb_x) < 30 and abs(index_y - thumb_y) < 30:
                pyautogui.click()
                pyautogui.sleep(1)

    cv2.imshow("virtual Mouse", frame)

    if cv2.waitKey(1) == ('q'):
        break

cap.release()
cv2.destroyAllWindows()