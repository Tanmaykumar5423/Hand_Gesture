import time

import cv2
import pyautogui

from gesture_detector import GestureDetector


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera.")

    detector = GestureDetector()
    last_action_time = 0.0
    is_alt_down = False
    scroll_delay = 0.25
    shortcut_delay = 0.8
    scroll_amount = 200
    volume_delay = 0.18
    volume_step = 1

    action_labels = {
        "scroll_down": "Scrolling Down",
        "scroll_up": "Scrolling Up",
        "alt_tab": "Switching Windows",
        "volume_up": "Volume Up",
        "volume_down": "Volume Down",
        "stop": "Stopped",
    }

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            frame = cv2.flip(frame, 1)
            gesture, frame = detector.detect_gesture(frame)

            now = time.time()
            if gesture == "scroll_down" and now - last_action_time >= scroll_delay:
                pyautogui.scroll(-scroll_amount)
                last_action_time = now
            elif gesture == "scroll_up" and now - last_action_time >= scroll_delay:
                pyautogui.scroll(scroll_amount)
                last_action_time = now
            elif gesture == "alt_tab" and now - last_action_time >= shortcut_delay:
                if not is_alt_down:
                    pyautogui.keyDown("alt")
                    is_alt_down = True

                pyautogui.press("tab")
                last_action_time = now
            elif gesture == "volume_up" and now - last_action_time >= volume_delay:
                for _ in range(volume_step):
                    pyautogui.press("volumeup")
                last_action_time = now
            elif gesture == "volume_down" and now - last_action_time >= volume_delay:
                for _ in range(volume_step):
                    pyautogui.press("volumedown")
                last_action_time = now
            elif gesture != "alt_tab" and is_alt_down:
                pyautogui.keyUp("alt")
                is_alt_down = False

            label = action_labels.get(gesture, gesture)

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
        if is_alt_down:
            pyautogui.keyUp("alt")
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
