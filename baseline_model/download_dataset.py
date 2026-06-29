from pathlib import Path
from torchvision.datasets import CIFAR10

# -------------------------------------------------
# Project paths
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"

print(f"Project Root : {PROJECT_ROOT}")
print(f"Dataset Path : {DATASET_DIR}")

# -------------------------------------------------
# Download CIFAR-10
# -------------------------------------------------

print("\nDownloading CIFAR-10...\n")

train_dataset = CIFAR10(
    root=str(DATASET_DIR),
    train=True,
    download=True,
)

test_dataset = CIFAR10(
    root=str(DATASET_DIR),
    train=False,
    download=True,
)

print(f"Training Images : {len(train_dataset)}")
print(f"Testing Images  : {len(test_dataset)}")

print("\nDataset downloaded successfully.")