from abc import ABC, abstractmethod

class IAdminService(ABC):

    @abstractmethod
    def login(self, login, password):
        pass

    @abstractmethod
    def create_trip(self, data):
        pass

    @abstractmethod
    def update_place(self, place_id, data):
        pass

    @abstractmethod
    def delete_place(self, place_id):
        pass

    @abstractmethod
    def get_all_places(self):
        pass