from abc import ABC, abstractmethod

class IBookingService(ABC):

    @abstractmethod
    def book_trip(self, trip_id, user_id):
        pass

    @abstractmethod
    def cancel_booking(self, booking_id):
        pass

    @abstractmethod
    def get_user_bookings(self, user_id):
        pass