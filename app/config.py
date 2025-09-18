import os
from datetime import timedelta

class BaseConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "change_me")
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/leave_system")
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)

class DevelopmentConfig(BaseConfig):
    DEBUG = True

class ProductionConfig(BaseConfig):
    DEBUG = False

def get_config(env_name: str):
    env_name = (env_name or "development").lower()
    if env_name.startswith("prod"):
        return ProductionConfig
    return DevelopmentConfig
