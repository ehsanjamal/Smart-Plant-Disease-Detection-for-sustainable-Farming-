"""
flask_app.py
------------
Flask web app (backend + API) for the Smart Plant Disease Detection project.

This replaces the earlier Streamlit prototype with a traditional
HTML/CSS/JS front end talking to a Flask backend through a small JSON API.

Routes:
    GET  /            -> serves the main page (upload form)
    POST /predict      -> API route: accepts an uploaded image, returns
                          JSON with the predicted disease + treatment info

Usage:
    python app/flask_app.py
    Then open http://127.0.0.1:5000 in your browser.
"""

import os
import sys
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from flask import Flask, request, jsonify, render_template
from PIL import Image
from tensorflow.keras.models import load_model

from utils.config import SAVED_MODEL_PATH, CLASS_INDICES_PATH, IMAGE_SIZE
from app.disease_info import get_disease_info, list_covered_classes


##use for run program ##
app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
# ---------------------------------------------------------------------------
# Load model + class indices ONCE when the server starts
# (not on every request - that would be very slow)
# ---------------------------------------------------------------------------
model = None
class_indices = None


def load_resources():
    """Loads the trained model and class-index mapping into memory."""
    global model, class_indices

    if os.path.exists(SAVED_MODEL_PATH):
        model = load_model(SAVED_MODEL_PATH)
        print(f"[OK] Model loaded from {SAVED_MODEL_PATH}")
    else:
        print(f"[WARN] No model found at {SAVED_MODEL_PATH}")

    if os.path.exists(CLASS_INDICES_PATH):
        with open(CLASS_INDICES_PATH, "r") as f:
            raw = json.load(f)
            class_indices = {int(k): v for k, v in raw.items()}
        print(f"[OK] Class indices loaded ({len(class_indices)} classes)")
    else:
        print(f"[WARN] No class indices found at {CLASS_INDICES_PATH}")


def preprocess_image(pil_image):
    """Resizes + normalizes an uploaded image to match model input."""
    img = pil_image.convert("RGB").resize(IMAGE_SIZE)
    arr = np.array(img) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr


def run_prediction(pil_image):
    """Runs the model on a single PIL image, returns top prediction + top-3."""
    arr = preprocess_image(pil_image)
    predictions = model.predict(arr)[0]

    top_idx = int(np.argmax(predictions))
    confidence = float(predictions[top_idx])
    class_name = class_indices[top_idx]

    top3_idx = np.argsort(predictions)[-3:][::-1]
    top3 = [
        {"class_name": class_indices[i], "confidence": float(predictions[i])}
        for i in top3_idx
    ]

    return class_name, confidence, top3


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    """Serves the main upload page."""
    covered = list_covered_classes()
    display_names = [get_disease_info(c)["display_name"] for c in covered]
    return render_template(
        "index.html",
        model_ready=(model is not None and class_indices is not None),
        num_classes=len(covered),
        covered_classes=display_names,
    )


@app.route("/predict", methods=["POST"])
def predict():
    """
    API route. Expects a multipart/form-data POST with an 'image' file field.
    Returns JSON:
        {
          "success": true,
          "prediction": {
             "display_name": "...",
             "confidence": 0.94,
             "description": "...",
             "treatment": "...",
             "top3": [ {"display_name": "...", "confidence": 0.94}, ... ]
          }
        }
    or, on error:
        { "success": false, "error": "..." }
    """
    if model is None or class_indices is None:
        return jsonify({
            "success": False,
            "error": "Model is not loaded on the server. Train the model first."
        }), 503

    if "image" not in request.files:
        return jsonify({"success": False, "error": "No image file uploaded."}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"success": False, "error": "No file selected."}), 400

    try:
        pil_image = Image.open(file.stream)
    except Exception:
        return jsonify({"success": False, "error": "Uploaded file is not a valid image."}), 400

    class_name, confidence, top3 = run_prediction(pil_image)
    info = get_disease_info(class_name)

    top3_response = []
    for item in top3:
        item_info = get_disease_info(item["class_name"])
        top3_response.append({
            "display_name": item_info["display_name"],
            "confidence": item["confidence"],
        })

    return jsonify({
        "success": True,
        "prediction": {
            "display_name": info["display_name"],
            "confidence": confidence,
            "description": info["description"],
            "treatment": info["treatment"],
            "top3": top3_response,
        }
    })


if __name__ == "__main__":
    load_resources()
    app.run(debug=True)
