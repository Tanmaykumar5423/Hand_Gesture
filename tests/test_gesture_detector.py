import unittest
from src.gesture_detector import GestureDetector

class TestGestureDetector(unittest.TestCase):

    def setUp(self):
        self.detector = GestureDetector()

    def test_detect_fist(self):
        # Simulate a frame with a fist gesture
        frame_with_fist = ...  # Replace with actual frame data
        result = self.detector.detect_fist(frame_with_fist)
        self.assertTrue(result)

    def test_detect_open_hand(self):
        # Simulate a frame with an open hand gesture
        frame_with_open_hand = ...  # Replace with actual frame data
        result = self.detector.detect_open_hand(frame_with_open_hand)
        self.assertTrue(result)

    def test_detect_both_hands_closed(self):
        # Simulate a frame with both hands closed
        frame_with_both_hands_closed = ...  # Replace with actual frame data
        result = self.detector.detect_fist(frame_with_both_hands_closed)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()