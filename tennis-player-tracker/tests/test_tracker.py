import unittest
from src.tracker.player_detector import PlayerDetector
from src.tracker.movement_tracker import MovementTracker

class TestPlayerTracker(unittest.TestCase):

    def setUp(self):
        self.detector = PlayerDetector()
        self.tracker = MovementTracker()

    def test_load_model(self):
        model_loaded = self.detector.load_model()
        self.assertTrue(model_loaded)

    def test_detect_players(self):
        # Assuming we have a test frame
        test_frame = ...  # Replace with an actual frame for testing
        detections = self.detector.detect_players(test_frame)
        self.assertIsInstance(detections, list)

    def test_update_tracks(self):
        test_detections = [...]  # Replace with actual test detections
        self.tracker.update_tracks(test_detections)
        tracks = self.tracker.get_tracks()
        self.assertIsInstance(tracks, dict)

if __name__ == '__main__':
    unittest.main()