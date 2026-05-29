from bson import ObjectId
from repository.interfaces.booking_repository_interface import IBookingRepository

class BookingRepository(IBookingRepository):
    # Тепер ми приймаємо db як аргумент, а не імпортуємо його
    def __init__(self, db):
        self.collection = db["bookings"] # Використовуй квадратні дужки для назви колекції

    def create(self, booking_data):
        result = self.collection.insert_one(booking_data)
        return str(result.inserted_id)

    def delete(self, booking_id):
        self.collection.delete_one({"_id": ObjectId(booking_id)})

    def get_by_user(self, user_id):
        return list(self.collection.find({"user_id": user_id}))

    def get_by_id(self, booking_id):
        return self.collection.find_one({"_id": ObjectId(booking_id)})