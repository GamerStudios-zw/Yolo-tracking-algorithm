from ultralytics import YOLO

from utils.config import CONFIDENCE_THRESHOLD, MODEL_PATH


class Detector:
    def __init__(self, model_path=MODEL_PATH, confidence_threshold=CONFIDENCE_THRESHOLD):
        if not model_path.exists():
            raise FileNotFoundError(f"YOLO model not found at '{model_path}'.")
        self.confidence_threshold = confidence_threshold
        self.model = YOLO(str(model_path))
        self.class_names = self.model.names
        print(
            f"Detector initialized with YOLO model '{model_path}' "
            f"(confidence >= {self.confidence_threshold})."
        )

    def detect(self, frame):
        detections = []

        results = self.model(frame, verbose=False)[0]
        for box in results.boxes:
            confidence = float(box.conf[0])
            if confidence < self.confidence_threshold:
                continue

            x1, y1, x2, y2 = box.xyxy[0].tolist()
            x = int(x1)
            y = int(y1)
            w = int(x2 - x1)
            h = int(y2 - y1)
            if w <= 0 or h <= 0:
                continue

            cls_id = int(box.cls[0])
            label = self.class_names.get(cls_id, str(cls_id))
            detections.append({
                "bbox": (x, y, w, h),
                "label": label,
                "confidence": confidence
            })

        # Keep return structure compatible with the existing pipeline.
        return detections, None, None
