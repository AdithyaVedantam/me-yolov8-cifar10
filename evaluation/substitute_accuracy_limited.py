from ultralytics import YOLO
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

model = YOLO(
    PROJECT_ROOT /
    "attacker/weights/substitute_limited-3/weights/best.pt"
)

results = model.val(
    data=str(PROJECT_ROOT / "dataset"),
    imgsz=32
)

print("\n===== SUBSTITUTE MODEL =====")
print(f"Top1 Accuracy : {results.top1:.4f}")
print(f"Top5 Accuracy : {results.top5:.4f}")