from pathlib import Path
from urllib.request import urlretrieve

import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python.vision import hand_landmarker
from mediapipe.tasks.python.vision.core.vision_task_running_mode import (
    VisionTaskRunningMode,
)


MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/1/hand_landmarker.task"
)
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "hand_landmarker.task"


class GestureDetector:
    def __init__(self):
        self._ensure_model()
        options = hand_landmarker.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
            running_mode=VisionTaskRunningMode.IMAGE,
            num_hands=2,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6,
        )
        self.detector = hand_landmarker.HandLandmarker.create_from_options(options)

    @staticmethod
    def _ensure_model():
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        if not MODEL_PATH.exists():
            urlretrieve(MODEL_URL, MODEL_PATH)

    @staticmethod
    def _is_finger_extended(landmarks, tip_id, pip_id):
        return landmarks[tip_id].y < landmarks[pip_id].y

    def _hand_state(self, hand_landmarks):
        landmarks = hand_landmarks.landmark
        extended_fingers = 0

        # Ignore the thumb for a simple, reliable first version.
        for tip_id, pip_id in ((8, 6), (12, 10), (16, 14), (20, 18)):
            if self._is_finger_extended(landmarks, tip_id, pip_id):
                extended_fingers += 1

        if extended_fingers == 0:
            return "fist"
        if extended_fingers == 4:
            return "open"
        return "other"

    def _landmarks_to_state(self, hand_landmarks):
        extended_fingers = 0

        for tip_id, pip_id in ((8, 6), (12, 10), (16, 14), (20, 18)):
            if self._is_finger_extended(hand_landmarks, tip_id, pip_id):
                extended_fingers += 1

        if extended_fingers == 0:
            return "fist"
        if extended_fingers == 4:
            return "open"
        return "other"

    def detect_gesture(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.detector.detect(mp_image)

        if not result.hand_landmarks:
            return "stop", frame

        fist_count = 0
        open_count = 0

        for hand_landmarks in result.hand_landmarks:
            state = self._landmarks_to_state(hand_landmarks)
            if state == "fist":
                fist_count += 1
            elif state == "open":
                open_count += 1

        if open_count >= 1:
            return "stop", frame
        if fist_count >= 2:
            return "scroll_up", frame
        if fist_count == 1:
            return "scroll_down", frame

        return "stop", frame