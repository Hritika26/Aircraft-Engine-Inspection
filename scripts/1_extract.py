import cv2
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

os.makedirs(config.FRAMES_DIR, exist_ok=True)
video_path = os.path.join(config.DATA_DIR, "engine.mov")
cap = cv2.VideoCapture(video_path)

frame_id = 0
while True:
    success, frame = cap.read()
    if not success:
        break
    frame_id += 1
    if frame_id % 30 == 0:
        cv2.imwrite(os.path.join(config.FRAMES_DIR, f"frame_{frame_id:04d}.jpg"), frame)

cap.release()
print(f"Extraction complete. Frames saved in {config.FRAMES_DIR}")