import cv2


def draw_results(frame, tracked_objects, counts, fps=None):
    # 1. Draw Objects
    for obj in tracked_objects:
        x, y, w, h = obj["bbox"]
        label = obj["label"]
        obj_id = obj["id"]

        color = (0, 255, 0)
        cv2.rectangle(frame, (int(x), int(y)), (int(x + w), int(y + h)), color, 2)

        text = f"ID: {obj_id} | {label}"
        (text_w, text_h), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
        cv2.rectangle(frame, (int(x), int(y - 20)), (int(x + text_w), int(y)), color, -1)
        cv2.putText(frame, text, (int(x), int(y - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)

    # 2. Draw Count Summary
    panel_height = max(60, 30 + (len(counts) * 30))
    cv2.rectangle(frame, (0, 0), (260, panel_height), (0, 0, 0), -1)
    cv2.putText(frame, "COUNTS:", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    y_offset = 60
    for label, count in counts.items():
        count_text = f"{label}: {count}"
        cv2.putText(frame, count_text, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        y_offset += 30

    # 3. Draw FPS
    if fps is not None:
        fps_text = f"FPS: {int(fps)}"
        cv2.putText(frame, fps_text, (10, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
