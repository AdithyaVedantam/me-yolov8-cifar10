from pathlib import Path
from ultralytics import YOLO

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_DIR = PROJECT_ROOT / "dataset"
WEIGHTS_DIR = PROJECT_ROOT / "baseline_model" / "weights"

WEIGHTS_DIR.mkdir(parents=True, exist_ok=True)

print(f"Project Root : {PROJECT_ROOT}")
print(f"Dataset Path : {DATASET_DIR}")
print(f"Weights Path : {WEIGHTS_DIR}")

model = YOLO("yolov8n-cls.pt")

model.train(
    data=str(DATASET_DIR),
    epochs=20,
    imgsz=32,
    batch=128,
    project=str(WEIGHTS_DIR),
    name="baseline",
)