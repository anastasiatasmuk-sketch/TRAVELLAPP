from bson import ObjectId
from domain.models.place import Place
from repository.interfaces.place_repository_interface import IPlaceRepository

class PlaceRepository:
    def __init__(self, db):
        # Тепер ми беремо колекцію з бази, яку нам передав контейнер
        self.collection = db["places"]

    def get_all(self, filters=None):
        query = filters if filters else {}
        raw_places = self.collection.find(query)
        return [Place.from_dict(p) for p in raw_places]

    def get_by_id(self, place_id):
        raw_place = self.collection.find_one({"_id": ObjectId(place_id)})
        return Place.from_dict(raw_place) if raw_place else None

    # ... решта методів (create, update, delete) залишаються без змін ...

    def create(self, place):
        # Створення нового туру через адмінку
        result = self.collection.insert_one(place.to_dict())
        return str(result.inserted_id)

    def update(self, place_id, data):
        # Оновлення туру
        self.collection.update_one({"_id": ObjectId(place_id)}, {"$set": data})

    def delete(self, place_id):
        # Видалення туру
        self.collection.delete_one({"_id": ObjectId(place_id)})