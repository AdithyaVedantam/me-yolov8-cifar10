from ultralytics import YOLO
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

victim = YOLO(
    PROJECT_ROOT /
    "baseline_model/weights/baseline-2/weights/best.pt"
)

substitute = YOLO(
    PROJECT_ROOT /
    "attacker/weights/substitute_limited-3/weights/best.pt"
)

TESTSET = PROJECT_ROOT / "dataset" / "test"

agree = 0
total = 0

for class_folder in TESTSET.iterdir():

    if not class_folder.is_dir():
        continue

    for image in class_folder.iterdir():

        victim_pred = victim.predict(
            source=str(image),
            verbose=False
        )[0].probs.top1

        substitute_pred = substitute.predict(
            source=str(image),
            verbose=False
        )[0].probs.top1

        if victim_pred == substitute_pred:
            agree += 1

        total += 1

print("\n===== LIMITED QUERY FIDELITY =====")
print(f"Agreement : {agree}/{total}")
print(f"Fidelity  : {agree/total*100:.2f}%")