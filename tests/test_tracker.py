import unittest
from pathlib import Path
import sys


sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from tracking.tracker import Tracker  # noqa: E402


class TrackerTests(unittest.TestCase):
    def test_first_update_returns_registered_objects(self):
        tracker = Tracker()
        detections = [
            {"bbox": (10, 10, 20, 20), "label": "person", "confidence": 0.9},
            {"bbox": (50, 50, 20, 20), "label": "car", "confidence": 0.8},
        ]
        tracked = tracker.update(detections)

        self.assertEqual(len(tracked), 2)
        self.assertEqual({obj["label"] for obj in tracked}, {"person", "car"})
        self.assertEqual({obj["id"] for obj in tracked}, {0, 1})


if __name__ == "__main__":
    unittest.main()
