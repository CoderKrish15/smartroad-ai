"""
train.py
--------
Download dataset from Roboflow and train YOLOv8 model.
Run this ONCE before using predict or processor.
"""

from roboflow import Roboflow
from ultralytics import YOLO
from pathlib import Path

# ── Roboflow config ───────────────────────────────────────────
API_KEY    = "nYMgklUEY5vCZ79cYlkB"
WORKSPACE  = "farzad"
PROJECT    = "pothole_segmentation_yolov8"
VERSION    = 1
# ─────────────────────────────────────────────────────────────

# ── Training config ───────────────────────────────────────────
EPOCHS     = 10       # increase for better accuracy
IMG_SIZE   = 640
BATCH      = 8        
DEVICE     = "cpu"    
# ─────────────────────────────────────────────────────────────


def download_dataset():
    print("[Dataset] Connecting to Roboflow...")
    rf      = Roboflow(api_key=API_KEY)
    project = rf.workspace(WORKSPACE).project(PROJECT)
    dataset = project.version(VERSION).download("yolov8")
    print(f"[Dataset] Downloaded to: {dataset.location}")
    return dataset.location


def train(data_yaml_path):
    print(f"\n[Train] Starting training...")
    print(f"        Epochs: {EPOCHS} | Size: {IMG_SIZE} | Device: {DEVICE}")
    model = YOLO("yolov8n.pt")   # downloads base weights automatically
    model.train(
        data=data_yaml_path,
        epochs=EPOCHS,
        imgsz=IMG_SIZE,
        batch=BATCH,
        device=DEVICE,
        project="runs",
        name="pothole_train",
        exist_ok=True,
        verbose=True
    )
    best = Path("runs/pothole_train/weights/best.pt")
    print(f"\n[Train] Complete! Best weights saved to: {best}")
    return str(best)


if __name__ == "__main__":
    # Step 1 — Download
    dataset_path = download_dataset()

    # Step 2 — Find data.yaml
    data_yaml = None
    for p in Path(dataset_path).rglob("data.yaml"):
        data_yaml = str(p)
        break

    if not data_yaml:
        print("[Error] data.yaml not found. Check dataset path.")
        exit(1)

    print(f"[Train] Using config: {data_yaml}")

    # Step 3 — Train
    train(data_yaml)
