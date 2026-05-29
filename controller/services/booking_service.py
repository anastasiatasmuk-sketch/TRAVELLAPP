from controller.services.interfaces.booking_service_interface import IBookingService
from repository.booking_repository import BookingRepository
from repository.interfaces.booking_repository_interface import IBookingRepository

class BookingService (IBookingService):
    def __init__(self, booking_repo: IBookingRepository):
        self.booking_repo = booking_repo

    def book_trip(self, trip_id, user_id):
        return self.booking_repo.create(trip_id, user_id)

    def cancel_booking(self, booking_id):
        return self.booking_repo.delete(booking_id)

    def get_user_bookings(self, user_id):
        return self.booking_repo.get_by_user(user_id)