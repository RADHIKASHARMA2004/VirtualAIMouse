import cv2
import pyautogui
import time
import threading
from handDetector import handDetector
import tkinter as tk
from tkinter import ttk

class Settings:
    enable_mouse = True
    smoothing_factor = 0.35

settings = Settings()

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

detector = handDetector(detectionCon=0.8, maxHands=1)
screen_width, screen_height = pyautogui.size()
prev_x, prev_y = 0, 0
last_action_time = 0
cooldown = 1
dragging = False

def move_mouse(x, y):
    pyautogui.moveTo(x, y)

def run_virtual_mouse():
    global prev_x, prev_y, last_action_time, dragging
    action_text = ""

    while True:
        success, img = cap.read()
        if not success:
            break
        img = cv2.flip(img, 1)
        img = detector.findHands(img)
        lmList, _ = detector.findPosition(img, draw=True)
        handedness = detector.handedness
        current_time = time.time()
        action_text = ""

        if settings.enable_mouse and len(lmList) != 0:
            fingers = detector.fingersUp()

            # Screenshot
            if fingers == [1, 1, 1, 1, 1] and current_time - last_action_time > cooldown:
                pyautogui.screenshot("screenshot.png")
                action_text = "Screenshot Taken"
                last_action_time = current_time

            # Fullscreen
            elif fingers == [0, 0, 0, 0, 0] and current_time - last_action_time > cooldown:
                pyautogui.press("f11")
                action_text = "Toggled Fullscreen"
                last_action_time = current_time

            # Right Click
            elif fingers == [0, 0, 0, 0, 1] and current_time - last_action_time > cooldown:
                pyautogui.click(button='right')
                action_text = "Right Click"
                last_action_time = current_time

            # Scroll Up
            elif fingers == [0, 1, 1, 0, 0] and current_time - last_action_time > 0.3:
                pyautogui.scroll(30)
                action_text = "Scroll Up"
                last_action_time = current_time

            # Scroll Down
            elif fingers == [0, 1, 0, 1, 0] and current_time - last_action_time > 0.3:
                pyautogui.scroll(-30)
                action_text = "Scroll Down"
                last_action_time = current_time

            # Left Click (Index + Thumb pinch)
            if fingers[0] == 1 and fingers[1] == 1 and sum(fingers) == 2:
                dist, _, _ = detector.findDistance(4, 8, img, draw=False)
                if dist < 40 and current_time - last_action_time > 0.5:
                    pyautogui.click()
                    action_text = "Left Click"
                    last_action_time = current_time

            # Drag & Drop
            if fingers[0] == 1 and fingers[1] == 1 and sum(fingers) == 2:
                dist, _, _ = detector.findDistance(4, 8, img, draw=False)
                if dist < 40:
                    if not dragging:
                        pyautogui.mouseDown()
                        dragging = True
                        action_text = "Drag Start"
                else:
                    if dragging:
                        pyautogui.mouseUp()
                        dragging = False
                        action_text = "Drag Stop"

            # Move Cursor (only index up)
            if fingers == [0, 1, 0, 0, 0]:
                index = lmList[8]
                target_x = screen_width / img.shape[1] * index[1]
                target_y = screen_height / img.shape[0] * index[2]
                dx, dy = target_x - prev_x, target_y - prev_y
                dist = (dx ** 2 + dy ** 2) ** 0.5

                factor = min(max(settings.smoothing_factor, 0.05), 0.5 if dist < 80 else 1.0)
                smoothed_x = prev_x + dx * factor
                smoothed_y = prev_y + dy * factor

                move_mouse(smoothed_x, smoothed_y)
                prev_x, prev_y = smoothed_x, smoothed_y

                # Draw red cursor on hand
                cv2.circle(img, (index[1], index[2]), 15, (0, 0, 255), cv2.FILLED)

        if action_text:
            cv2.putText(img, action_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (50, 200, 0), 3)

        cv2.imshow("Virtual Mouse", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def launch_gui():
    root = tk.Tk()
    root.title("Virtual Mouse Control Panel")
    root.geometry("300x180")

    def toggle_mouse():
        settings.enable_mouse = not settings.enable_mouse
        status_label.config(text=f"Status: {'ON' if settings.enable_mouse else 'OFF'}")

    def update_smoothing(val):
        settings.smoothing_factor = float(val)

    status_label = ttk.Label(root, text="Status: ON", font=("Arial", 12))
    status_label.pack(pady=10)

    toggle_btn = ttk.Button(root, text="Toggle Mouse Control", command=toggle_mouse)
    toggle_btn.pack(pady=10)

    ttk.Label(root, text="Smoothing Factor:").pack()
    smooth_slider = ttk.Scale(root, from_=0.01, to=1.0, value=settings.smoothing_factor, command=update_smoothing)
    smooth_slider.pack(padx=10, fill='x')

    ttk.Label(root, text="Press 'Q' in camera window to quit").pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    threading.Thread(target=run_virtual_mouse, daemon=True).start()
    launch_gui()
