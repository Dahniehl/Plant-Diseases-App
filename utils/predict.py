"""
utils/predict.py
================
Image preprocessing and model inference utilities.
"""

import numpy as np
from PIL import Image
import io

IMG_SIZE = (224, 224)

CLASS_NAMES = [
    "Tomato_Bacterial_Spot",
    "Tomato_Early_Blight",
    "Tomato_Late_Blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_Leaf_Spot",
    "Tomato_Spider_Mites",
    "Tomato_Target_Spot",
    "Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato_Mosaic_Virus",
    "Tomato_Healthy",
]


def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """
    Load image from raw bytes, resize to 224x224,
    normalise to [0,1], and return as a batched numpy array.
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize(IMG_SIZE, Image.LANCZOS)
    arr = np.array(img, dtype=np.float32) / 255.0
    return np.expand_dims(arr, axis=0)          # shape: (1, 224, 224, 3)


def predict(model, image_bytes: bytes) -> dict:
    """
    Run inference on image bytes.
    Returns dict with class_name, confidence, and all class probabilities.
    """
    arr = preprocess_image(image_bytes)
    probs = model.predict(arr, verbose=0)[0]     # shape: (10,)

    idx        = int(np.argmax(probs))
    class_name = CLASS_NAMES[idx]
    confidence = float(probs[idx]) * 100         # percentage

    all_probs = {
        CLASS_NAMES[i]: round(float(probs[i]) * 100, 2)
        for i in range(len(CLASS_NAMES))
    }

    return {
        "class_name":  class_name,
        "confidence":  round(confidence, 2),
        "all_probs":   all_probs,
    }
