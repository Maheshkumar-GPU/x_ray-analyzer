"""
Standalone Inference Script
------------------------------
Loads the trained MobileNetV2 model and runs a prediction on a single
image, printing the predicted label and confidence. Useful for quickly
verifying a trained model before deploying it to the backend.

Usage:
    python inference.py path/to/xray_image.png
"""

import sys

import cv2
import numpy as np
import tensorflow as tf

from model_config import MODEL_OUTPUT_PATH, IMG_SIZE, CLASS_NAMES


def preprocess(image_path: str) -> np.ndarray:
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Could not read image at {image_path}")

    resized = cv2.resize(image, IMG_SIZE, interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_GRAY2RGB)
    arr = rgb.astype(np.float32) / 255.0
    return np.expand_dims(arr, axis=0)


def main():
    if len(sys.argv) != 2:
        print("Usage: python inference.py path/to/xray_image.png")
        sys.exit(1)

    image_path = sys.argv[1]

    if not MODEL_OUTPUT_PATH.exists():
        print(f"Trained model not found at {MODEL_OUTPUT_PATH}. Run train_model.py first.")
        sys.exit(1)

    model = tf.keras.models.load_model(str(MODEL_OUTPUT_PATH))
    input_tensor = preprocess(image_path)

    prediction = model.predict(input_tensor, verbose=0).flatten()
    abnormal_prob = float(prediction[0])

    if abnormal_prob >= 0.5:
        label = CLASS_NAMES[1]
        confidence = abnormal_prob
    else:
        label = CLASS_NAMES[0]
        confidence = 1.0 - abnormal_prob

    print(f"Prediction: {label}")
    print(f"Confidence: {confidence * 100:.2f}%")


if __name__ == "__main__":
    main()
