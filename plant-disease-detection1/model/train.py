"""
train.py
--------
Trains the leaf disease classifier and saves the model + class index mapping.

Usage:
    python model/train.py

Requirements:
    - data/processed/train, data/processed/val must already exist
      (run utils/prepare_dataset.py first)
"""

import os
import sys
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

from utils.config import (
    TRAIN_DIR,
    VAL_DIR,
    IMAGE_SIZE,
    BATCH_SIZE,
    SEED,
    INITIAL_EPOCHS,
    FINE_TUNE_EPOCHS,
    SAVED_MODEL_PATH,
    CLASS_INDICES_PATH,
    TRAINING_HISTORY_PATH,
    MODEL_DIR,
)
from model.model_builder import build_model, unfreeze_for_fine_tuning


def get_data_generators():
    """Creates train/val data generators with augmentation on the training set."""
    train_datagen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=25,
        width_shift_range=0.15,
        height_shift_range=0.15,
        shear_range=0.1,
        zoom_range=0.15,
        horizontal_flip=True,
        fill_mode="nearest",
    )

    val_datagen = ImageDataGenerator(rescale=1.0 / 255)

    train_gen = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        seed=SEED,
    )

    val_gen = val_datagen.flow_from_directory(
        VAL_DIR,
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        seed=SEED,
        shuffle=False,
    )

    return train_gen, val_gen


def save_class_indices(train_gen):
    """Saves {class_name: index} mapping so the app can decode predictions later."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    # invert so it's {index: class_name} for easy lookup during inference
    index_to_class = {v: k for k, v in train_gen.class_indices.items()}
    with open(CLASS_INDICES_PATH, "w") as f:
        json.dump(index_to_class, f, indent=2)
    print(f"Saved class index mapping to: {CLASS_INDICES_PATH}")


def save_history(history_initial, history_fine=None):
    combined = {
        "initial": history_initial.history,
        "fine_tune": history_fine.history if history_fine else None,
    }
    with open(TRAINING_HISTORY_PATH, "w") as f:
        json.dump(combined, f, indent=2)
    print(f"Saved training history to: {TRAINING_HISTORY_PATH}")


def train():
    print("Loading data...")
    train_gen, val_gen = get_data_generators()
    num_classes = len(train_gen.class_indices)
    print(f"Found {num_classes} classes.")

    save_class_indices(train_gen)

    print("\nBuilding model (MobileNetV2 base, frozen)...")
    model, base_model = build_model(num_classes)
    model.summary()

    os.makedirs(MODEL_DIR, exist_ok=True)

    callbacks = [
        EarlyStopping(monitor="val_loss", patience=3, restore_best_weights=True),
        ModelCheckpoint(
            SAVED_MODEL_PATH, monitor="val_accuracy", save_best_only=True, verbose=1
        ),
    ]

    print("\n=== Phase 1: training with frozen base ===")
    history_initial = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=INITIAL_EPOCHS,
        callbacks=callbacks,
    )

    print("\n=== Phase 2: fine-tuning (unfreezing top layers) ===")
    model = unfreeze_for_fine_tuning(model, base_model)
    history_fine = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=FINE_TUNE_EPOCHS,
        callbacks=callbacks,
    )

    # final save (in case last epoch wasn't the best-checkpointed one, this
    # ensures a model file always exists at the expected path)
    model.save(SAVED_MODEL_PATH)
    print(f"\nModel saved to: {SAVED_MODEL_PATH}")

    save_history(history_initial, history_fine)

    print("\nTraining complete.")


if __name__ == "__main__":
    train()
