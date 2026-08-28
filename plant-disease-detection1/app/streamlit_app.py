"""
streamlit_app.py
-----------------
Streamlit web app: upload a leaf photo, get the predicted disease,
confidence score, and a sustainable treatment tip.

Usage:
    streamlit run app/streamlit_app.py
"""

import os
import sys
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import streamlit as st
from PIL import Image
from tensorflow.keras.models import load_model

from utils.config import SAVED_MODEL_PATH, CLASS_INDICES_PATH, IMAGE_SIZE
from app.disease_info import get_disease_info, list_covered_classes


# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Smart Plant Disease Detection",
    page_icon="🌿",
    layout="centered",
)


# ---------------------------------------------------------------------------
# Cached loaders (so the model isn't reloaded on every interaction)
# ---------------------------------------------------------------------------
@st.cache_resource
def load_trained_model():
    if not os.path.exists(SAVED_MODEL_PATH):
        return None
    return load_model(SAVED_MODEL_PATH)


@st.cache_resource
def load_class_indices():
    if not os.path.exists(CLASS_INDICES_PATH):
        return None
    with open(CLASS_INDICES_PATH, "r") as f:
        # keys were saved as strings in JSON; convert back to int
        raw = json.load(f)
        return {int(k): v for k, v in raw.items()}


def preprocess_image(pil_image):
    """Resizes + normalizes an uploaded image to match model input."""
    img = pil_image.convert("RGB").resize(IMAGE_SIZE)
    arr = np.array(img) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr


def predict(model, class_indices, pil_image):
    arr = preprocess_image(pil_image)
    predictions = model.predict(arr)[0]
    top_idx = int(np.argmax(predictions))
    confidence = float(predictions[top_idx])
    class_name = class_indices[top_idx]

    # also return top-3 for extra context in the UI
    top3_idx = np.argsort(predictions)[-3:][::-1]
    top3 = [(class_indices[i], float(predictions[i])) for i in top3_idx]

    return class_name, confidence, top3


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
st.title("🌿 Smart Plant Disease Detection")
st.caption("Upload a leaf photo to detect disease and get a sustainable treatment tip.")

with st.sidebar:
    st.header("ℹ️ About")
    covered = list_covered_classes()
    st.write(f"Knowledge base currently covers **{len(covered)}** disease/health classes "
              f"across multiple crops (Apple, Blueberry, Cherry, Corn, Grape, Orange, "
              f"Peach, Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato).")
    with st.expander("See covered classes"):
        for c in covered:
            st.write(f"- {get_disease_info(c)['display_name']}")

model = load_trained_model()
class_indices = load_class_indices()

if model is None or class_indices is None:
    st.warning(
        "⚠️ No trained model found yet.\n\n"
        "This app expects `model/plant_disease_model.h5` and "
        "`model/class_indices.json` to exist. Run `python model/train.py` "
        "first (see Step 2 in the README), then restart this app."
    )
    st.stop()

uploaded_file = st.file_uploader(
    "Upload a leaf image", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    pil_image = Image.open(uploaded_file)
    st.image(pil_image, caption="Uploaded leaf image", use_container_width=True)

    with st.spinner("Analyzing leaf image..."):
        class_name, confidence, top3 = predict(model, class_indices, pil_image)

    info = get_disease_info(class_name)

    st.subheader(f"🔍 Prediction: {info['display_name']}")
    st.metric("Confidence", f"{confidence * 100:.1f}%")

    if confidence < 0.5:
        st.info(
            "Confidence is fairly low — try a clearer, well-lit, close-up "
            "photo of a single leaf for a more reliable result."
        )

    st.markdown("**About this condition:**")
    st.write(info["description"])

    st.markdown("**🌱 Sustainable treatment suggestion:**")
    st.write(info["treatment"])

    with st.expander("See top 3 predictions"):
        for name, conf in top3:
            label = get_disease_info(name)["display_name"]
            st.write(f"- {label}: {conf * 100:.1f}%")

else:
    st.info("👆 Upload a leaf image to get started.")

st.markdown("---")
st.caption(
    "Built for the Smart Plant Disease Detection for Sustainable Farming project. "
    "Predictions are AI-generated and should be confirmed with a local agricultural "
    "expert before taking major action."
)
