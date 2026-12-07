import os
import uuid

from flask import Blueprint, jsonify, request
from backend.config import Config
from backend.models.mobilenet_model import predict_image

recognition_bp = Blueprint("recognition", __name__)

os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

@recognition_bp.route("/recognition/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({"error": "Image is required"}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "No selected image"}), 400

    if not file.filename.lower().endswith(
        (".jpg", ".jpeg", ".png")
    ):
        return jsonify({"error": "Invalid image format"}), 400

    filename = str(uuid.uuid4()) + ".jpg"
    filepath = os.path.join(Config.UPLOAD_FOLDER, filename)

    file.save(filepath)

    try:
        result = predict_image(filepath)

        return jsonify({
            "status": "success",
            "result": result,
            "notice": (
                "AI prediction is only a suggestion. "
                "Clothing alone cannot reliably identify ethnicity."
            )
        })

    except RuntimeError as e:
        return jsonify({"error": str(e)}), 503

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if os.path.exists(filepath):
            os.remove(filepath)