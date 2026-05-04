from database.mongo_connection import db
from bson import ObjectId  

class BookingRepository:
    def __init__(self):
        self.collection = db.bookings

    def create(self, booking_data):
        result = self.collection.insert_one(booking_data)
        return str(result.inserted_id)

    def delete(self, booking_id):
        self.collection.delete_one({"_id": ObjectId(booking_id)})

    def get_by_user(self, user_id):
        return list(self.collection.find({"user_id": user_id}))

    def get_by_id(self, booking_id):
        return self.collection.find_one({"_id": ObjectId(booking_id)})