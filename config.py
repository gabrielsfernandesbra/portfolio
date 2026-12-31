import os

class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY")

    SESSION_COOKIE_HTTPONLY = True

    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = (
        os.environ.get("FLASK_ENVIRONMENT") == "production"
    )

    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
