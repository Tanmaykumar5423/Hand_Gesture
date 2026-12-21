from types import SimpleNamespace
import unittest

from src.gesture_detector import GestureDetector


def _make_landmarks(overrides):
    """Build 21 neutral hand landmarks with (x, y) overrides by landmark index."""
    points = [SimpleNamespace(x=0.5, y=0.5) for _ in range(21)]
    for idx, y in overrides.items():
        points[idx] = SimpleNamespace(x=0.5, y=y)
    return points


class TestGestureDetector(unittest.TestCase):
    def setUp(self):
        # Bypass model download/MediaPipe initialization for pure landmark logic tests.
        self.detector = GestureDetector.__new__(GestureDetector)

    def test_thumbs_up(self):
        landmarks = _make_landmarks({0: 0.7, 2: 0.5, 4: 0.2})
        self.assertEqual(self.detector._hand_state(landmarks), "thumbs_up")

    def test_thumbs_down(self):
        landmarks = _make_landmarks({0: 0.3, 2: 0.5, 4: 0.8})
        self.assertEqual(self.detector._hand_state(landmarks), "thumbs_down")

    def test_victory(self):
        landmarks = _make_landmarks({6: 0.6, 8: 0.2, 10: 0.6, 12: 0.2})
        self.assertEqual(self.detector._hand_state(landmarks), "victory")

    def test_three_fingers(self):
        landmarks = _make_landmarks({6: 0.6, 8: 0.2, 10: 0.6, 12: 0.2, 14: 0.6, 16: 0.2})
        self.assertEqual(self.detector._hand_state(landmarks), "three_fingers")

    def test_four_fingers(self):
        landmarks = _make_landmarks({
            6: 0.6, 8: 0.2,
            10: 0.6, 12: 0.2,
            14: 0.6, 16: 0.2,
            18: 0.6, 20: 0.2,
        })
        self.assertEqual(self.detector._hand_state(landmarks), "four_fingers")

    def test_fist(self):
        landmarks = _make_landmarks({0: 0.5, 2: 0.5, 4: 0.5})
        self.assertEqual(self.detector._hand_state(landmarks), "fist")


if __name__ == "__main__":
    unittest.main()
