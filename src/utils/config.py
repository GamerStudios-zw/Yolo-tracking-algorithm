from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "src" / "yolov8n.pt"
DATA_FILE = PROJECT_ROOT / "data" / "counts.json"

CONFIDENCE_THRESHOLD = 0.5
CAMERA_SOURCE = 0
