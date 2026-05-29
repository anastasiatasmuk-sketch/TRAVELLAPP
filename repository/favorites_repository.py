class FavoritesRepository:
    def __init__(self, db):
        self.collection = db["favorites"] # Припускаю, що колекція називається "favorites"

    # Додай цей метод:
    def get_favorites_by_user(self, user_id):
        # Шукаємо запис для користувача
        favorite_doc = self.collection.find_one({"user_id": user_id})
        # Повертаємо список ID або порожній список, якщо нічого не знайдено
        return favorite_doc.get("favorites", []) if favorite_doc else []

    def add(self, user_id, place_id):
        # Додає place_id у список favorites для вказаного користувача
        # $addToSet додає значення, лише якщо його там ще немає
        self.collection.update_one(
            {"user_id": user_id},
            {"$addToSet": {"favorites": place_id}},
            upsert=True
        )

    def remove(self, user_id, place_id):
        # Видаляє place_id зі списку favorites
        self.collection.update_one(
            {"user_id": user_id},
            {"$pull": {"favorites": place_id}}
        )