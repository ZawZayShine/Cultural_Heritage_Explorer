import os
import numpy as np
from PIL import Image
# import tensorflow as tf

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "../../trained_model/mobilenetv2.keras"
)

model = None

CLASS_NAMES = [
    "Bamar",
    "Kachin",
    "Kayah",
    "Kayin",
    "Chin",
    "Mon",
    "Rakhine",
    "Shan"
]

def load_model():

    global model

    if os.path.exists(MODEL_PATH):
        from tensorflow.keras.models import load_model as keras_load

        model = keras_load(MODEL_PATH)

    return model

def predict_image(image_path):

    global model

    if model is None:
        load_model()

    if model is None:
        raise RuntimeError("Trained model not found")

    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224))

    image_array = np.array(image, dtype=np.float32)
    image_array = np.expand_dims(image_array, axis=0)

    prediction = model.predict(image_array, verbose=0)[0]

    index = int(np.argmax(prediction))

    return {
        "predicted_group": CLASS_NAMES[index],
        "confidence": float(prediction[index] * 100)
    }