from database.mongo_connection import db
from bson import ObjectId
from domain.models.place import Place

class PlaceRepository:
    def __init__(self):
        self.collection = db.places

    def get_all(self):
        return [Place.from_dict(doc) for doc in self.collection.find()]

    def create(self, place):
        result = self.collection.insert_one(place.to_dict())
        return str(result.inserted_id)

    def get_by_id(self, place_id):
        doc = self.collection.find_one({"_id": ObjectId(place_id)})
        return Place.from_dict(doc) if doc else None

    def delete(self, place_id):
        self.collection.delete_one({"_id": ObjectId(place_id)})

    def update(self, place_id, updated_data):
        self.collection.update_one(
            {"_id": ObjectId(place_id)},
            {"$set": updated_data}
        )