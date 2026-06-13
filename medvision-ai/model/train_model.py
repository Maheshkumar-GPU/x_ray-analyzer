"""
MobileNetV2 Transfer Learning - Training Script
==================================================
Trains a binary classifier (Normal vs Possible Abnormality) on top of a
MobileNetV2 backbone pretrained on ImageNet.

Expects dataset/images/ and dataset/labels.csv produced by dataset_prep.py.

Usage:
    python train_model.py
"""

import csv
import shutil

import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator

from model_config import (
    IMAGES_DIR,
    LABELS_CSV,
    OUTPUT_DIR,
    MODEL_OUTPUT_PATH,
    BACKEND_MODEL_PATH,
    IMG_SIZE,
    BATCH_SIZE,
    EPOCHS,
    LEARNING_RATE,
    VALIDATION_SPLIT,
    CLASS_NAMES,
)


def load_dataframe():
    """Load labels.csv into lists of filepaths and labels."""
    import pandas as pd  # local import to keep top-level deps minimal for inference

    if not LABELS_CSV.exists():
        raise FileNotFoundError(
            f"{LABELS_CSV} not found. Run dataset_prep.py first."
        )

    df = pd.read_csv(LABELS_CSV)
    df["filepath"] = df["filename"].apply(lambda f: str(IMAGES_DIR / f))
    df["label_str"] = df["label_name"]
    return df


def build_model() -> tf.keras.Model:
    """Build a MobileNetV2-based binary classifier."""
    base_model = MobileNetV2(
        input_shape=(*IMG_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    base_model.trainable = False  # freeze backbone for transfer learning

    inputs = layers.Input(shape=(*IMG_SIZE, 3))
    x = base_model(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(64, activation="relu")(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(1, activation="sigmoid")(x)  # binary: P(Possible Abnormality)

    model = models.Model(inputs, outputs)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=LEARNING_RATE),
        loss="binary_crossentropy",
        metrics=["accuracy", tf.keras.metrics.AUC(name="auc")],
    )
    return model


def main():
    df = load_dataframe()
    print(f"Loaded {len(df)} labeled images.")
    print(df["label_str"].value_counts())

    datagen = ImageDataGenerator(
        rescale=1.0 / 255.0,
        validation_split=VALIDATION_SPLIT,
        rotation_range=5,
        zoom_range=0.05,
        horizontal_flip=False,  # X-rays are orientation-sensitive
    )

    train_gen = datagen.flow_from_dataframe(
        df,
        x_col="filepath",
        y_col="label_str",
        target_size=IMG_SIZE,
        class_mode="binary",
        classes=CLASS_NAMES,
        batch_size=BATCH_SIZE,
        subset="training",
        shuffle=True,
    )

    val_gen = datagen.flow_from_dataframe(
        df,
        x_col="filepath",
        y_col="label_str",
        target_size=IMG_SIZE,
        class_mode="binary",
        classes=CLASS_NAMES,
        batch_size=BATCH_SIZE,
        subset="validation",
        shuffle=False,
    )

    model = build_model()
    model.summary()

    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=3, restore_best_weights=True
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.5, patience=2
        ),
    ]

    model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS,
        callbacks=callbacks,
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    model.save(MODEL_OUTPUT_PATH)
    print(f"Model saved to {MODEL_OUTPUT_PATH}")

    # Convenience: copy directly into backend so the API can use it immediately.
    try:
        BACKEND_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MODEL_OUTPUT_PATH, BACKEND_MODEL_PATH)
        print(f"Model also copied to {BACKEND_MODEL_PATH}")
    except Exception as exc:
        print(f"Could not copy model to backend automatically: {exc}")


if __name__ == "__main__":
    main()
