"""
predict_single_image.py
------------------------
Command-line tool to run a single leaf image through the trained model
and print the prediction. Useful for quick testing without launching the
full Streamlit app, or for generating results for a thesis report.

Usage:
    python model/predict_single_image.py path/to/leaf.jpg
"""

import os
import sys
import json
import argparse

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model

from utils.config import SAVED_MODEL_PATH, CLASS_INDICES_PATH, IMAGE_SIZE
from app.disease_info import get_disease_info


def load_class_indices():
    with open(CLASS_INDICES_PATH, "r") as f:
        raw = json.load(f)
        return {int(k): v for k, v in raw.items()}


def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB").resize(IMAGE_SIZE)
    arr = np.array(img) / 255.0
    return np.expand_dims(arr, axis=0)


def main():
    parser = argparse.ArgumentParser(description="Predict disease from a leaf image.")
    parser.add_argument("image_path", help="Path to a leaf image (jpg/png)")
    args = parser.parse_args()

    if not os.path.exists(args.image_path):
        print(f"Error: image not found at {args.image_path}")
        sys.exit(1)

    if not os.path.exists(SAVED_MODEL_PATH):
        print(f"Error: no trained model found at {SAVED_MODEL_PATH}. Run model/train.py first.")
        sys.exit(1)

    print("Loading model...")
    model = load_model(SAVED_MODEL_PATH)
    class_indices = load_class_indices()

    print(f"Analyzing: {args.image_path}")
    arr = preprocess_image(args.image_path)
    predictions = model.predict(arr)[0]
    top_idx = int(np.argmax(predictions))
    confidence = float(predictions[top_idx])
    class_name = class_indices[top_idx]
    info = get_disease_info(class_name)

    print("\n" + "=" * 50)
    print(f"Prediction:  {info['display_name']}")
    print(f"Confidence:  {confidence * 100:.1f}%")
    print(f"Description: {info['description']}")
    print(f"Treatment:   {info['treatment']}")
    print("=" * 50)

    top3_idx = np.argsort(predictions)[-3:][::-1]
    print("\nTop 3 predictions:")
    for i in top3_idx:
        name = get_disease_info(class_indices[i])["display_name"]
        print(f"  - {name}: {predictions[i] * 100:.1f}%")


if __name__ == "__main__":
    main()
