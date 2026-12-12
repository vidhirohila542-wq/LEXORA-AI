import os
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-only-change-this")
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024
