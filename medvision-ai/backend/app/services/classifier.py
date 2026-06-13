"""
AI Screening Classifier
-------------------------
Loads a MobileNetV2-based transfer-learning model (trained via
`model/train_model.py`) and performs binary classification:

    0 -> Normal
    1 -> Possible Abnormality

If no trained model file is found (e.g. on first run / hackathon demo
without GPU training time), the classifier falls back to a deterministic
"mock" classifier based on simple image statistics. This keeps the entire
pipeline runnable end-to-end out of the box.
"""

import logging
import numpy as np
import cv2

from app.config import MODEL_PATH, MODEL_INPUT_SIZE, CLASS_NAMES

logger = logging.getLogger(__name__)

_model = None
_model_load_attempted = False


def _try_load_model():
    """Attempt to load the Keras/TensorFlow model lazily (only once)."""
    global _model, _model_load_attempted

    if _model_load_attempted:
        return _model

    _model_load_attempted = True

    if not MODEL_PATH.exists():
        logger.warning(
            "No trained model found at %s. Falling back to mock classifier.",
            MODEL_PATH,
        )
        return None

    try:
        # Imported lazily so the app can start even if TensorFlow is heavy/missing.
        from tensorflow.keras.models import load_model
        _model = load_model(str(MODEL_PATH))
        logger.info("Loaded MobileNetV2 model from %s", MODEL_PATH)
    except Exception as exc:  # pragma: no cover - defensive
        logger.exception("Failed to load model: %s", exc)
        _model = None

    return _model


def _preprocess_for_model(gray_image: np.ndarray) -> np.ndarray:
    """Resize + normalize + convert a grayscale image to a 3-channel batch tensor."""
    resized = cv2.resize(gray_image, MODEL_INPUT_SIZE, interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_GRAY2RGB)
    arr = rgb.astype(np.float32) / 255.0
    return np.expand_dims(arr, axis=0)  # shape: (1, H, W, 3)


def _mock_classify(enhanced_gray: np.ndarray) -> dict:
    """
    Deterministic, lightweight heuristic classifier used when no trained
    model is available. NOT a real diagnostic algorithm - for demo purposes
    only so the full pipeline can run without a trained model.

    Heuristic: images with high local variance / many bright outlier
    regions are flagged as "Possible Abnormality" with a confidence derived
    from normalized variance.
    """
    variance = float(np.var(enhanced_gray)) / 255.0
    # Normalize into a pseudo-probability between 0 and 1
    abnormal_prob = float(np.clip(variance / 50.0, 0.05, 0.95))

    if abnormal_prob >= 0.5:
        label = CLASS_NAMES[1]
        confidence = abnormal_prob
    else:
        label = CLASS_NAMES[0]
        confidence = 1.0 - abnormal_prob

    return {"label": label, "confidence": round(confidence, 4)}


def classify_image(enhanced_gray: np.ndarray) -> dict:
    """
    Classify an enhanced grayscale X-ray image.

    Returns:
        dict with keys: "label" (str) and "confidence" (float, 0-1)
    """
    model = _try_load_model()

    if model is None:
        return _mock_classify(enhanced_gray)

    try:
        input_tensor = _preprocess_for_model(enhanced_gray)
        prediction = model.predict(input_tensor, verbose=0)

        # Support both sigmoid (single output) and softmax (2-output) heads
        prediction = np.array(prediction).flatten()
        if prediction.size == 1:
            abnormal_prob = float(prediction[0])
        else:
            abnormal_prob = float(prediction[1])

        if abnormal_prob >= 0.5:
            label = CLASS_NAMES[1]
            confidence = abnormal_prob
        else:
            label = CLASS_NAMES[0]
            confidence = 1.0 - abnormal_prob

        return {"label": label, "confidence": round(confidence, 4)}

    except Exception as exc:  # pragma: no cover - defensive
        logger.exception("Model inference failed, falling back to mock: %s", exc)
        return _mock_classify(enhanced_gray)
