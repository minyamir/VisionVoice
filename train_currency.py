from ultralytics import YOLO
import os


# -----------------------------
# Currency AI Training
# -----------------------------

# Dataset location
DATASET_PATH = "dataset/currency"


# Check dataset exists
if not os.path.exists(DATASET_PATH):
    print("Dataset not found!")
    print(
        "Create: dataset/currency/birr_10, birr_50, birr_100"
    )
    exit()


print("Loading YOLO classification model...")


# Small model (good for laptop and mobile later)
model = YOLO(
    "yolo11n-cls.pt"
)


print("Starting currency training...")


model.train(

    # Dataset folder
    data=DATASET_PATH,

    # Training rounds
    epochs=50,

    # Image size
    imgsz=224,

    # Batch size
    batch=16,

    # Save results
    project="runs/currency",

    name="birr_classifier"
)


print("Training completed!")


print(
    "Your trained model is here:"
)

print(
    "runs/currency/birr_classifier/weights/best.pt"
)