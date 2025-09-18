import os
from typing import Optional
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId
from ..extensions import mongo

ADMIN_COLLECTION = "admin_users"


def hash_password(password: str) -> str:
    return generate_password_hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    if not password_hash:
        return False
    return check_password_hash(password_hash, password)


def find_admin_by_email(email: str) -> Optional[dict]:
    if not email:
        return None
    return mongo.db[ADMIN_COLLECTION].find_one({"email": email})


def get_admin_by_id(admin_id: str) -> Optional[dict]:
    try:
        return mongo.db[ADMIN_COLLECTION].find_one({"_id": ObjectId(admin_id)})
    except Exception:
        return None


def ensure_admin_indexes():
    mongo.db[ADMIN_COLLECTION].create_index("email", unique=True)


def seed_default_admin():
    ensure_admin_indexes()
    email = os.getenv("ADMIN_DEFAULT_EMAIL")
    password = os.getenv("ADMIN_DEFAULT_PASSWORD")
    if not email or not password:
        return False
    existing = find_admin_by_email(email)
    if existing:
        return False
    mongo.db[ADMIN_COLLECTION].insert_one(
        {
            "email": email,
            "name": "Administrator",
            "password_hash": hash_password(password),
        }
    )
    return True
