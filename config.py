import os

# Get the path to the Aircraft-Engine-Inspection folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define all paths relative to BASE_DIR
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")
FRAMES_DIR = os.path.join(BASE_DIR, "frames")
CROPS_DIR = os.path.join(BASE_DIR, "crops")