from abc import ABC, abstractmethod

class ITripService(ABC):

    @abstractmethod
    def create_trip(self, data):
        pass

    @abstractmethod
    def update_trip(self, trip_id, data):
        pass

    @abstractmethod
    def delete_trip(self, trip_id):
        pass