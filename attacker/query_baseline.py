from ultralytics import YOLO
from pathlib import Path
import shutil
import random

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "baseline_model" / "weights" / "baseline-2" / "weights" / "best.pt"

INPUT_DATASET = PROJECT_ROOT / "dataset" / "test"
OUTPUT_DATASET = PROJECT_ROOT / "dataset" / "synthetic_limited"

QUERIES_PER_CLASS = 100

random.seed(42)

model = YOLO(str(MODEL_PATH))

if OUTPUT_DATASET.exists():
    shutil.rmtree(OUTPUT_DATASET)

OUTPUT_DATASET.mkdir(parents=True)

print("Victim model loaded.")
print(f"Rate limit enabled: {QUERIES_PER_CLASS*10} queries")
print(f"{QUERIES_PER_CLASS} random images per original class\n")

queries = 0

for class_folder in sorted(INPUT_DATASET.iterdir()):

    if not class_folder.is_dir():
        continue

    images = list(class_folder.glob("*"))

    sampled_images = random.sample(images, QUERIES_PER_CLASS)

    for image_path in sampled_images:

        result = model.predict(
            source=str(image_path),
            verbose=False
        )[0]

        predicted_class = result.names[result.probs.top1]

        save_folder = OUTPUT_DATASET / predicted_class
        save_folder.mkdir(exist_ok=True)

        shutil.copy(image_path, save_folder / image_path.name)

        queries += 1

print("\n===== QUERY LIMITING =====")
print(f"Allowed queries : {queries}")
print(f"Blocked queries : {10000 - queries}")