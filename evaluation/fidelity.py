from ultralytics import YOLO
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

victim = YOLO(
    PROJECT_ROOT /
    "baseline_model/weights/baseline-2/weights/best.pt"
)

substitute = YOLO(
    PROJECT_ROOT /
    "attacker/weights/substitute/weights/best.pt"
)

test_dir = PROJECT_ROOT / "dataset/test"

agreement = 0
total = 0

for class_folder in test_dir.iterdir():

    if not class_folder.is_dir():
        continue

    for image in class_folder.iterdir():

        victim_pred = victim.predict(
            str(image),
            verbose=False
        )[0].probs.top1

        substitute_pred = substitute.predict(
            str(image),
            verbose=False
        )[0].probs.top1

        if victim_pred == substitute_pred:
            agreement += 1

        total += 1

print("\n========== FIDELITY ==========")
print(f"Agreement : {agreement}/{total}")
print(f"Fidelity  : {agreement/total*100:.2f}%")