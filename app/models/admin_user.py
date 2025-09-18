from dataclasses import dataclass
from typing import Optional
from flask_login import UserMixin
from ..extensions import mongo

@dataclass
class AdminUser(UserMixin):
    id: str
    email: str
    name: str

    def get_id(self) -> str:  # Flask-Login
        return self.id

    @staticmethod
    def from_document(doc: dict) -> "AdminUser":
        return AdminUser(
            id=str(doc.get("_id")),
            email=doc.get("email", ""),
            name=doc.get("name", "Admin"),
        )

    @staticmethod
    def get_by_id(user_id: str) -> Optional["AdminUser"]:
        doc = mongo.db.admin_users.find_one({"_id": mongo.db.ObjectId(user_id)}) if hasattr(mongo.db, "ObjectId") else None
        if not doc:
            # Fallback if ObjectId import is not available through mongo.db
            from bson import ObjectId
            doc = mongo.db.admin_users.find_one({"_id": ObjectId(user_id)})
        return AdminUser.from_document(doc) if doc else None
