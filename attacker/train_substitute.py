from ultralytics import YOLO
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# CHANGE THIS TO SWITCH DATASETS
DATASET = PROJECT_ROOT / "dataset" / "synthetic_limited"

SAVE_DIR = PROJECT_ROOT / "attacker" / "weights"

SAVE_DIR.mkdir(exist_ok=True)

model = YOLO("yolov8n-cls.pt")

model.train(
    data=str(DATASET),
    imgsz=32,
    epochs=20,
    batch=128,
    project=str(SAVE_DIR),
    name="substitute_limited"
)

print("\nLimited substitute model training complete.")