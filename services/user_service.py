from services.interfaces.user_service_interface import IUserService
from repository.user_repository import UserRepository
from domain.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash

class UserService(IUserService):

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def register_user(self, user_data):
        # Перевіряємо, чи користувач вже існує
        if self.user_repo.get_by_email(user_data["email"]):
            raise Exception("Користувач з такою поштою вже існує!")
        
        # Хешуємо пароль для безпеки
        hashed_password = generate_password_hash(user_data["password"])
        
        # Створюємо об'єкт User, чітко передаючи параметри, які є в моделі
        user = User(
            name=user_data.get("name"),
            email=user_data.get("email"),
            password=hashed_password  # передаємо вже захешований пароль
        )
        
        # Передаємо об'єкт у репозиторій
        self.user_repo.create(user)
        return user

    def login_user(self, email, password):
        user_data = self.user_repo.get_by_email(email)
        if not user_data:
            raise Exception("Користувача не знайдено!")
        
        # Дістаємо пароль залежно від того, що повернув репозиторій (об'єкт чи словник)
        hashed_password = user_data.get("password") if isinstance(user_data, dict) else user_data.password
        
        if not check_password_hash(hashed_password, password):
            raise Exception("Невірний пароль!")
            
        return user_data

    def logout_user(self):
        return "logout"

    def delete_user(self, user_id):
        self.user_repo.delete(user_id)