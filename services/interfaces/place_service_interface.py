from abc import ABC, abstractmethod

class IPlaceService(ABC):

    @abstractmethod
    def get_all_places(self):
        pass

    @abstractmethod
    def get_place(self, place_id):
        pass

    @abstractmethod
    def search_places(self, query):
        pass

    @abstractmethod
    def get_popular_places(self):
        pass