"""
app.py
======
Plant Disease Detection, Classification & Recommendation System
Flask Web Application — Federal University Dutsin-Ma Final Year Project

Run:
    python app.py
Then open:  http://127.0.0.1:5000
"""

import os
import json
from flask import Flask, request, jsonify, render_template
import tensorflow as tf

from utils.predict import predict, CLASS_NAMES
from utils.recommendations import get_recommendation

# ── App setup ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024   # 10 MB upload limit

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "bmp", "webp"}
MODEL_PATH = os.path.join("model", "plant_disease_model.h5")

# ── Load model once at startup ────────────────────────────────────────────────
model = None

def load_model():
    global model
    if not os.path.exists(MODEL_PATH):
        print(
            f"\n[WARNING] Model file not found at '{MODEL_PATH}'.\n"
            "Please run train_model.py first to train and save the model.\n"
            "The app will start but predictions will not work until the model is present.\n"
        )
        return
    print(f"[INFO] Loading model from {MODEL_PATH} ...")
    model = tf.keras.models.load_model(MODEL_PATH)
    print("[INFO] Model loaded successfully.")


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Render the main upload page."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict_route():
    """
    Accept a tomato leaf image upload, run inference,
    and return classification + recommendation as JSON.
    """
    if model is None:
        return jsonify({
            "error": "Model not loaded. Please train the model first (run train_model.py)."
        }), 503

    if "image" not in request.files:
        return jsonify({"error": "No image file provided."}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": f"Unsupported file type. Please upload one of: {', '.join(ALLOWED_EXTENSIONS)}"
        }), 400

    try:
        image_bytes = file.read()
        result      = predict(model, image_bytes)
        rec         = get_recommendation(result["class_name"])

        return jsonify({
            "success":      True,
            "class_name":   result["class_name"],
            "display_name": rec["display_name"],
            "confidence":   result["confidence"],
            "pathogen":     rec["pathogen"],
            "description":  rec["description"],
            "symptoms":     rec["symptoms"],
            "management":   rec["management"],
            "severity":     rec["severity"],
            "all_probs":    result["all_probs"],
        })

    except Exception as e:
        app.logger.error(f"Prediction error: {e}")
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


@app.route("/health")
def health():
    """Health check endpoint."""
    return jsonify({
        "status":       "ok",
        "model_loaded": model is not None,
        "classes":      CLASS_NAMES,
    })


# ── Entry point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    load_model()
    app.run(debug=True, host="0.0.0.0", port=5000)
