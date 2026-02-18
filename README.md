# YOLO Tracking And Counting

This project runs real-time YOLOv8 detection, centroid-based tracking, and persistent per-class counting.

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python src/main.py
```

Press `q` to quit.

## Output

- Model file: `src/yolov8n.pt`
- Count persistence: `data/counts.json`

## Tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```
