import time

import cv2

from camera.camera import Camera
from counting.counter import Counter
from detection.detector import Detector
from tracking.tracker import Tracker
from utils.config import CAMERA_SOURCE
from utils.visualization import draw_results


def main():
    print("Initializing modules...")
    camera = Camera(source=CAMERA_SOURCE)
    detector = Detector()
    tracker = Tracker()
    counter = Counter()
    print("Modules initialized.")

    time.sleep(1.0)
    prev_frame_time = 0.0

    try:
        while True:
            frame = camera.get_frame()
            if frame is None:
                break

            now = time.time()
            fps = 1 / (now - prev_frame_time) if prev_frame_time > 0 else 0.0
            prev_frame_time = now

            detections, _, _ = detector.detect(frame)
            tracked_objects = tracker.update(detections)
            counts = counter.update(tracked_objects)
            draw_results(frame, tracked_objects, counts, fps=fps)

            cv2.imshow("YOLO Object Counter", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
