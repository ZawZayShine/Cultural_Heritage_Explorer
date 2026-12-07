import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "cultural-explorer-secret")

    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", 3306))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "cultural_explorer")

    UPLOAD_FOLDER = os.path.join(
        os.path.dirname(__file__), "uploads"
    )

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024