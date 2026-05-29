from controller.services.interfaces.user_service_interface import IUserService
from repository.interfaces.user_repository_interface import IUserRepository
from repository.user_repository import UserRepository
from domain.models.user import User

class UserService (IUserService):
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def register_user(self, user_data):
        if self.user_repo.get_by_email(user_data["email"]):
            raise Exception("User already exists")
        user = User(**user_data)
        self.user_repo.create(user)
        return user

    def delete_user(self, user_id):
        self.user_repo.delete(user_id)