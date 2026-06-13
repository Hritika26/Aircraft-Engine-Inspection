# Aircraft Engine Inspection Assistant
### ML Component of: Smart Headwear for Aircraft Inspection (Group 57, IIT Mandi)

An automated ML pipeline that uses a custom-trained YOLOv8 model to detect 9 aircraft 
engine components from inspection footage and generate a pass/fail verification report. 
This repository contains the computer-side software component of a larger wearable 
inspection system built around a Raspberry Pi and Head-Down Display.

---

## Project Context

This pipeline is the AI verification layer of a smart headwear system for aircraft 
inspection. The headwear (Raspberry Pi + HDD + camera) records inspection footage, 
which is then passed to this pipeline on a computer to verify which components were 
viewed and generate a completeness report.

---

## Pipeline

Input Video → Frame Extraction → YOLOv8 Detection → Component Verification → Inspection Report

1. `1_extract.py` — extracts frames from inspection video using OpenCV
2. `2_detect.py` — runs YOLOv8 detection, saves cropped detections per class
3. `3_verify.py` — checks detected classes against expected parts, writes `inspection_report.txt`

---

## Component Classes

The model detects 9 aircraft engine components:

| Class Index | Label | Mapping  |
|-------------|-------|----------|
| 0           | A     | Part 1   |
| 1           | B     | Part 2   |
| 2           | C     | Part 3   |
| 3           | D     | Part 4   |
| 4           | E     | Part 5   |
| 5           | F     | Part 6   |
| 6           | G     | Part 7   |
| 7           | H     | Part 8   |
| 8           | I     | Part 9   |

---

## Training Details

- **Base model:** YOLOv8n (pretrained, transfer learned)
- **Dataset:** ~388 frames extracted from a 6-minute aircraft engine inspection video 
  using FFmpeg (1 fps)
- **Annotation:** Manual bounding box annotation using LabelImg in YOLO format, 
  9 component classes (A–I)
- **Training command:**
```bash
  yolo train model=yolov8n.pt data=engine_data.yaml epochs=100 imgsz=640
```
- **Output:** `models/best.pt` — best weights saved automatically based on validation loss

---

## Results

![Confusion Matrix](results/confusion_matrix.png)
![PR Curve](results/BoxPR_curve.png)
![F1 Curve](results/BoxF1_curve.png)

**Generalization test:** Validated on unseen footage with different angles and lighting 
conditions — consistent detection confirmed across all 9 components.

---

## Tech Stack

- [YOLOv8 (Ultralytics)](https://github.com/ultralytics/ultralytics)
- OpenCV
- FFmpeg
- Python

---

## Setup & Usage

```bash
pip install -r requirements.txt

# Extract frames from a video
python scripts/1_extract.py

# Run detection
python scripts/2_detect.py

# Generate inspection report
python scripts/3_verify.py
```

Output: `inspection_report.txt` at project root with PASS/FAIL status.

---

## Project Structure
```
Aircraft-Engine-Inspection/
│
├── README.md
├── requirements.txt             # ultralytics, opencv-python
├── .gitignore
├── config.py                    # paths and confidence threshold settings
│
├── data/
│   ├── data.yaml                # YOLO dataset config (9 classes: A-I)
│   └── sample_frames/           # sample extracted frames from engine video
│
├── models/
│   └── best.pt                  # trained YOLOv8n weights (transfer learned)
│
├── scripts/
│   ├── 1_extract.py             # extracts frames from input video using OpenCV
│   ├── 2_detect.py              # runs YOLO detection, saves crops per class
│   └── 3_verify.py              # checks detected classes, writes inspection report
│
├── results/
│   ├── confusion_matrix.png     # per-class detection performance
│   ├── BoxPR_curve.png          # precision-recall curve
│   ├── BoxF1_curve.png          # F1 score curve
│   └── results.png              # training loss and mAP curves
│
└── reports/
    └── sample_inspection_report.txt   # sample PASS/FAIL output
```
---

## Future Improvements

- Confidence threshold tuning to reduce false positives
- Per-frame precision/recall analysis
- Real-time video stream support directly from Raspberry Pi camera
- Training on a larger, more varied dataset for improved generalization
