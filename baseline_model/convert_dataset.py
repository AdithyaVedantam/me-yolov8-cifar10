from pathlib import Path
from torchvision.datasets import CIFAR10
from PIL import Image

# -------------------------------------------------
# Project Paths
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_DIR = PROJECT_ROOT / "dataset"

TRAIN_DIR = DATASET_DIR / "train"
TEST_DIR = DATASET_DIR / "test"

# -------------------------------------------------
# Load CIFAR-10
# -------------------------------------------------

train_dataset = CIFAR10(
    root=str(DATASET_DIR),
    train=True,
    download=False
)

test_dataset = CIFAR10(
    root=str(DATASET_DIR),
    train=False,
    download=False
)

classes = train_dataset.classes

# -------------------------------------------------
# Create Folder Structure
# -------------------------------------------------

for cls in classes:
    (TRAIN_DIR / cls).mkdir(parents=True, exist_ok=True)
    (TEST_DIR / cls).mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# Save Training Images
# -------------------------------------------------

print("Saving training images...")

for index, (image, label) in enumerate(train_dataset):
    class_name = classes[label]
    image.save(TRAIN_DIR / class_name / f"{index}.png")

# -------------------------------------------------
# Save Testing Images
# -------------------------------------------------

print("Saving testing images...")

for index, (image, label) in enumerate(test_dataset):
    class_name = classes[label]
    image.save(TEST_DIR / class_name / f"{index}.png")

print("\nDataset conversion complete.")