"""
evaluate.py
-----------
Evaluates the trained model on the held-out test set and prints accuracy,
loss, and a per-class classification report.

Usage:
    python model/evaluate.py
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import load_model
from sklearn.metrics import classification_report, confusion_matrix

from utils.config import TEST_DIR, IMAGE_SIZE, BATCH_SIZE, SAVED_MODEL_PATH


def evaluate():
    if not os.path.exists(SAVED_MODEL_PATH):
        raise FileNotFoundError(
            f"No trained model found at {SAVED_MODEL_PATH}. Run model/train.py first."
        )

    print("Loading model...")
    model = load_model(SAVED_MODEL_PATH)

    test_datagen = ImageDataGenerator(rescale=1.0 / 255)
    test_gen = test_datagen.flow_from_directory(
        TEST_DIR,
        target_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        shuffle=False,
    )

    print("\nEvaluating on test set...")
    loss, accuracy = model.evaluate(test_gen)
    print(f"\nTest Loss: {loss:.4f}")
    print(f"Test Accuracy: {accuracy:.4f}")

    print("\nGenerating predictions for classification report...")
    predictions = model.predict(test_gen)
    y_pred = np.argmax(predictions, axis=1)
    y_true = test_gen.classes
    class_names = list(test_gen.class_indices.keys())

    print("\nClassification Report:")
    print(classification_report(y_true, y_pred, target_names=class_names))

    print("Confusion Matrix:")
    print(confusion_matrix(y_true, y_pred))


if __name__ == "__main__":
    evaluate()
