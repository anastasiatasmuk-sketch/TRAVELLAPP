from services.interfaces.favorites_service_interface import IFavoritesService
from repository.favorites_repository import FavoritesRepository

class FavoritesService(IFavoritesService):
    def __init__(self, repo: FavoritesRepository, place_repo):
        self.repo = repo
        self.place_repo = place_repo # Додаємо доступ до репозиторію місць

    def add_to_favorites(self, user_id, place_id):
        self.repo.add(user_id, place_id)

    def remove_from_favorites(self, user_id, place_id):
        self.repo.remove(user_id, place_id)
        
    def get_user_favorites(self, user_id):
        # 1. Отримуємо список ID з репозиторію обраного
        place_ids = self.repo.get_favorites_by_user(user_id)
        # 2. Повертаємо список об'єктів подорожей
        return [self.place_repo.get_by_id(pid) for pid in place_ids]