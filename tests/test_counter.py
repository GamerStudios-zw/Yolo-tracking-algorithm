import json
import tempfile
import unittest
from pathlib import Path
import sys


sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from counting.counter import Counter  # noqa: E402


class CounterTests(unittest.TestCase):
    def test_counts_unique_ids_once(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            counts_file = Path(tmp_dir) / "counts.json"
            counter = Counter(file_path=counts_file)

            first = [
                {"id": 1, "label": "person"},
                {"id": 2, "label": "car"},
            ]
            second = [
                {"id": 1, "label": "person"},
                {"id": 3, "label": "person"},
            ]

            counter.update(first)
            result = counter.update(second)

            self.assertEqual(result["person"], 2)
            self.assertEqual(result["car"], 1)
            self.assertTrue(counts_file.exists())

            with counts_file.open("r", encoding="utf-8") as file:
                payload = json.load(file)
                self.assertEqual(payload["totals"]["person"], 2)
                self.assertEqual(payload["totals"]["car"], 1)


if __name__ == "__main__":
    unittest.main()
