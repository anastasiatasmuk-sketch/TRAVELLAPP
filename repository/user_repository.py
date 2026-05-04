from database.mongo_connection import db
from bson import ObjectId
from domain.models.user import User

class UserRepository:
    def __init__(self):
        self.collection = db.users

    def create(self, user):
        result = self.collection.insert_one(user.to_dict())
        return str(result.inserted_id)

    def get_by_email(self, email):
        return self.collection.find_one({"email": email})

    def delete(self, user_id):
        self.collection.delete_one({"_id": ObjectId(user_id)})