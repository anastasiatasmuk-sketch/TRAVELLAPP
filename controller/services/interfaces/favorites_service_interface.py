from abc import ABC, abstractmethod

class IFavoritesService(ABC):

    @abstractmethod
    def add_to_favorites(self, user_id, place_id):
        pass

    @abstractmethod
    def remove_from_favorites(self, user_id, place_id):
        pass