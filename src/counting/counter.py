import json
from datetime import datetime
from pathlib import Path

from utils.config import DATA_FILE


class Counter:
    def __init__(self, file_path=DATA_FILE):
        self.file_path = Path(file_path)
        self.counted_ids = set()
        self.class_counts = {}
        self.load_data()

    def load_data(self):
        if self.file_path.exists():
            try:
                with self.file_path.open("r", encoding="utf-8") as file:
                    data = json.load(file)
                    self.class_counts = data.get("totals", {})
                    print(f"Loaded previous counts: {self.class_counts}")
            except Exception as exc:
                print(f"Error loading data: {exc}")
                self.class_counts = {}
        else:
            print("No previous data found. Starting fresh.")

    def save_data(self):
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            data = {
                "totals": self.class_counts,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except Exception as exc:
            print(f"Error saving data: {exc}")

    def update(self, tracked_objects):
        counts_changed = False
        for obj in tracked_objects:
            obj_id = obj["id"]
            label = obj["label"]
            if obj_id in self.counted_ids:
                continue

            self.counted_ids.add(obj_id)
            self.class_counts[label] = self.class_counts.get(label, 0) + 1
            print(f"Counted {label} (Total: {self.class_counts[label]})")
            counts_changed = True

        if counts_changed:
            self.save_data()

        return self.class_counts
