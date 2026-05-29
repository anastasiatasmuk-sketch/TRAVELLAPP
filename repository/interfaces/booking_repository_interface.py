from abc import ABC, abstractmethod

class IBookingRepository(ABC):

    @abstractmethod
    def create(self, booking_data): pass

    @abstractmethod
    def delete(self, booking_id): pass

    @abstractmethod
    def get_by_user(self, user_id): pass