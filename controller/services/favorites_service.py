from controller.services.interfaces.favorites_service_interface import IFavoritesService
from repository.favorites_repository import FavoritesRepository
from repository.interfaces.favorites_repository_interface import IFavoritesRepository

class FavoritesService (IFavoritesService):
    def __init__(self, repo: IFavoritesRepository):
        self.repo = repo

    def add_to_favorites(self, user_id, place_id):
        self.repo.add(user_id, place_id)

    def remove_from_favorites(self, user_id, place_id):
        self.repo.remove(user_id, place_id)