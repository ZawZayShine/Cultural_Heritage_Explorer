from flask import Flask, jsonify
from flask_cors import CORS

from backend.config import Config
from backend.routes.ethnic_routes import ethnic_bp
from backend.routes.festival_routes import festival_bp
from backend.routes.recognition_routes import recognition_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)

app.register_blueprint(ethnic_bp, url_prefix="/api")
app.register_blueprint(festival_bp, url_prefix="/api")
app.register_blueprint(recognition_bp, url_prefix="/api")

@app.route("/")
def home():
    return jsonify({
        "message": "Cultural Heritage Explorer API",
        "status": "Running"
    })

@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Backend API is working"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)