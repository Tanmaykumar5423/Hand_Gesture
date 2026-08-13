import time

import cv2
import pyautogui

from gesture_detector import GestureDetector


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera.")

    detector = GestureDetector()
    last_scroll_time = 0.0
    scroll_delay = 0.25
    scroll_amount = 200

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            frame = cv2.flip(frame, 1)
            gesture, frame = detector.detect_gesture(frame)

            now = time.time()
            if gesture == "scroll_down" and now - last_scroll_time >= scroll_delay:
                pyautogui.scroll(-scroll_amount)
                last_scroll_time = now
            elif gesture == "scroll_up" and now - last_scroll_time >= scroll_delay:
                pyautogui.scroll(scroll_amount)
                last_scroll_time = now

            label = {
                "scroll_down": "Scrolling Down",
                "scroll_up": "Scrolling Up",
                "stop": "Stopped",
            }.get(gesture, gesture)

            cv2.putText(
                frame,
                f"Gesture: {label}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )

            cv2.putText(
                frame,
                "Press q to quit",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
                cv2.LINE_AA,
            )

            cv2.imshow("Hand Gesture Scroll", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
