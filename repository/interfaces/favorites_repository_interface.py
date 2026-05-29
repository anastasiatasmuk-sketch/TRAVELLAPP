from abc import ABC, abstractmethod

class IFavoritesRepository(ABC):

    @abstractmethod
    def add(self, user_id, place_id): pass

    @abstractmethod
    def remove(self, user_id, place_id): pass