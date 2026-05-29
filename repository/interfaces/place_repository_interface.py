from abc import ABC, abstractmethod

class IPlaceRepository(ABC):

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, place_id):
        pass

    @abstractmethod
    def create(self, place):
        pass

    @abstractmethod
    def delete(self, place_id):
        pass

    @abstractmethod
    def update(self, place_id, updated_data):
        pass