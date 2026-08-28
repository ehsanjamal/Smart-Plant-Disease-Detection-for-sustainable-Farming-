"""
model_builder.py
-----------------
Builds a transfer-learning CNN for leaf disease classification using
MobileNetV2 (pretrained on ImageNet) as the base.
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import (
    GlobalAveragePooling2D,
    Dense,
    Dropout,
    Input,
)
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam

from utils.config import IMAGE_SIZE, LEARNING_RATE, FINE_TUNE_LEARNING_RATE


def build_model(num_classes):
    """
    Builds a MobileNetV2-based classifier with the base frozen.
    Returns the compiled Keras model and the base model (for later fine-tuning).
    """
    input_shape = IMAGE_SIZE + (3,)
    inputs = Input(shape=input_shape)

    base_model = MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights="imagenet",
    )
    base_model.trainable = False  # freeze for initial training

    x = base_model(inputs, training=False)
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.3)(x)
    x = Dense(128, activation="relu")(x)
    x = Dropout(0.2)(x)
    outputs = Dense(num_classes, activation="softmax")(x)

    model = Model(inputs, outputs)

    model.compile(
        optimizer=Adam(learning_rate=LEARNING_RATE),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )

    return model, base_model


def unfreeze_for_fine_tuning(model, base_model, num_layers_to_unfreeze=30):
    """
    Unfreezes the last `num_layers_to_unfreeze` layers of the base model
    and recompiles with a lower learning rate. Call this after the initial
    training phase to squeeze out extra accuracy.
    """
    base_model.trainable = True

    # keep all but the last N layers frozen
    for layer in base_model.layers[:-num_layers_to_unfreeze]:
        layer.trainable = False

    model.compile(
        optimizer=Adam(learning_rate=FINE_TUNE_LEARNING_RATE),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )

    return model
