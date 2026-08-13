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
FINGER_EXTENDED_MARGIN = 0.02
THUMB_EXTENDED_MARGIN = 0.04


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
        return landmarks[tip_id].y < landmarks[pip_id].y - FINGER_EXTENDED_MARGIN

    def _is_thumb_up(self, landmarks):
        return (
            landmarks[4].y < landmarks[2].y - THUMB_EXTENDED_MARGIN
            and landmarks[4].y < landmarks[0].y - THUMB_EXTENDED_MARGIN
        )

    def _is_thumb_down(self, landmarks):
        return (
            landmarks[4].y > landmarks[2].y + THUMB_EXTENDED_MARGIN
            and landmarks[4].y > landmarks[0].y + THUMB_EXTENDED_MARGIN
        )

    @staticmethod
    def _extended_finger_count(landmarks):
        count = 0
        for tip_id, pip_id in ((8, 6), (12, 10), (16, 14), (20, 18)):
            if GestureDetector._is_finger_extended(landmarks, tip_id, pip_id):
                count += 1
        return count

    def _hand_state(self, hand_landmarks):
        landmarks = hand_landmarks
        if hasattr(hand_landmarks, "landmark"):
            landmarks = hand_landmarks.landmark
        extended_count = self._extended_finger_count(landmarks)
        index_extended = self._is_finger_extended(landmarks, 8, 6)
        middle_extended = self._is_finger_extended(landmarks, 12, 10)
        ring_extended = self._is_finger_extended(landmarks, 16, 14)
        pinky_extended = self._is_finger_extended(landmarks, 20, 18)

        if self._is_thumb_up(landmarks) and not (
            index_extended or middle_extended or ring_extended or pinky_extended
        ):
            return "thumbs_up"

        if self._is_thumb_down(landmarks) and not (
            index_extended or middle_extended or ring_extended or pinky_extended
        ):
            return "thumbs_down"

        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            return "victory"

        if extended_count == 4:
            return "four_fingers"

        if extended_count == 3:
            return "three_fingers"

        if extended_count == 0:
            return "fist"

        return "other"

    def detect_gesture(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.detector.detect(mp_image)

        if not result.hand_landmarks:
            return "stop", frame

        victory_count = 0
        thumbs_up_count = 0
        thumbs_down_count = 0
        three_fingers_count = 0
        four_fingers_count = 0

        for hand_landmarks in result.hand_landmarks:
            state = self._hand_state(hand_landmarks)
            if state == "thumbs_up":
                thumbs_up_count += 1
            elif state == "thumbs_down":
                thumbs_down_count += 1
            elif state == "three_fingers":
                three_fingers_count += 1
            elif state == "four_fingers":
                four_fingers_count += 1
            elif state == "victory":
                victory_count += 1

        if thumbs_up_count >= 1:
            return "scroll_up", frame
        if thumbs_down_count >= 1:
            return "scroll_down", frame
        if three_fingers_count >= 1:
            return "volume_up", frame
        if four_fingers_count >= 1:
            return "volume_down", frame
        if victory_count >= 1:
            return "alt_tab", frame

        return "stop", frame