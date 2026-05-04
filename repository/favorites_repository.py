from database.mongo_connection import db

class FavoritesRepository:
    def __init__(self):
        self.collection = db.favorites

    def add(self, user_id, place_id):
        self.collection.update_one(
            {"user_id": user_id},
            {"$addToSet": {"places": place_id}},
            upsert=True
        )

    def remove(self, user_id, place_id):
        self.collection.update_one(
            {"user_id": user_id},
            {"$pull": {"places": place_id}}
        )