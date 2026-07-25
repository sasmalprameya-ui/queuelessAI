import os

class Config:
    SECRET_KEY = "queueless_ai_secret_key"

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    DATABASE = os.path.join(BASE_DIR, "database", "hospital.db")

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads", "receipts")