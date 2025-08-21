import cv2
import mediapipe as mp
import pyautogui

cap = cv2.VideoCapture(0)
hand_detector = mp.solutions.hands.Hands()
drawing_utils = mp.solutions.drawing_utils
screen_width, screen_height = pyautogui.size()
index_x, index_y = 0, 0
thumb_x, thumb_y = 0, 0
middle_x, middle_y = 0, 0
ring_x, ring_y = 0, 0

while True:
    _, frame = cap.read()
    frame = cv2.flip(frame, 1)
    frame_height, frame_width, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = hand_detector.process(rgb_frame)
    hands = output.multi_hand_landmarks
    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(frame, hand)
            landmarks = hand.landmark
            for id, landmark in enumerate(landmarks):
                x = int(landmark.x * frame_width)
                y = int(landmark.y * frame_height)

                # Index finger tip
                if id == 8:
                    cv2.circle(img=frame, center=(x, y), radius=10, color=(0, 255, 255))
                    index_x = screen_width / frame_width * x
                    index_y = screen_height / frame_height * y

                # Thumb tip
                if id == 4:
                    cv2.circle(img=frame, center=(x, y), radius=10, color=(255, 0, 255))
                    thumb_x = screen_width / frame_width * x
                    thumb_y = screen_height / frame_height * y

                # Middle finger tip
                if id == 12:
                    cv2.circle(img=frame, center=(x, y), radius=10, color=(0, 255, 0))
                    middle_x = screen_width / frame_width * x
                    middle_y = screen_height / frame_height * y

                # Ring finger tip
                if id == 16:
                    cv2.circle(img=frame, center=(x, y), radius=10, color=(0, 0, 255))
                    ring_x = screen_width / frame_width * x
                    ring_y = screen_height / frame_height * y

            # --- Actions ---
            # Left Click + Move → Thumb + Index
            if abs(index_y - thumb_y) < 20:
                pyautogui.click()
                pyautogui.sleep(1)
            elif abs(index_y - thumb_y) < 100:
                pyautogui.moveTo(index_x, index_y)

            # Right Click → Thumb + Middle
            if abs(middle_y - thumb_y) < 20:
                pyautogui.rightClick()
                pyautogui.sleep(1)

            # Scroll → Thumb + Ring
            if abs(ring_y - thumb_y) < 20:
                pyautogui.scroll(-50)  # negative = scroll down, positive = scroll up
                pyautogui.sleep(1)

    cv2.imshow('GestureMouse', frame)
    cv2.waitKey(1)
