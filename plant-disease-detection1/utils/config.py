"""
Central configuration for the Smart Plant Disease Detection project.
Edit values here instead of hardcoding them across scripts.
"""

import os

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

TRAIN_DIR = os.path.join(PROCESSED_DATA_DIR, "train")
VAL_DIR = os.path.join(PROCESSED_DATA_DIR, "val")
TEST_DIR = os.path.join(PROCESSED_DATA_DIR, "test")

MODEL_DIR = os.path.join(BASE_DIR, "model")
SAVED_MODEL_PATH = os.path.join(MODEL_DIR, "plant_disease_model.h5")
CLASS_INDICES_PATH = os.path.join(MODEL_DIR, "class_indices.json")
TRAINING_HISTORY_PATH = os.path.join(MODEL_DIR, "training_history.json")

# ---------------------------------------------------------------------------
# Data / training parameters
# ---------------------------------------------------------------------------
IMAGE_SIZE = (224, 224)   # required input size for MobileNetV2
BATCH_SIZE = 32
SEED = 42

# Train / val / test split ratios (must sum to 1.0)
TRAIN_SPLIT = 0.7
VAL_SPLIT = 0.15
TEST_SPLIT = 0.15

# Transfer learning settings
BASE_MODEL_NAME = "MobileNetV2"
INITIAL_EPOCHS = 10        # epochs with base model frozen
FINE_TUNE_EPOCHS = 5       # epochs after unfreezing top layers
LEARNING_RATE = 1e-3
FINE_TUNE_LEARNING_RATE = 1e-5

# Allowed image extensions when scanning the raw dataset
VALID_EXTENSIONS = (".jpg", ".jpeg", ".png")
