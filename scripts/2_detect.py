import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ultralytics import YOLO
import config

os.makedirs(config.CROPS_DIR, exist_ok=True)

model = YOLO(config.MODEL_PATH)

VIDEO_SOURCE = os.path.join(config.DATA_DIR, "sample_video.mp4")
RUN_NAME = "inspection_run"

model.predict(
    source=VIDEO_SOURCE,
    save_crop=True,
    project=config.CROPS_DIR,
    name=RUN_NAME
)
print(f"Detection complete. Cropped parts saved in {config.CROPS_DIR}/{RUN_NAME}")