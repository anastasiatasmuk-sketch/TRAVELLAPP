from abc import ABC, abstractmethod

class IUserService(ABC):

    @abstractmethod
    def register_user(self, data):
        pass

    @abstractmethod
    def login_user(self, email, password):
        pass

    @abstractmethod
    def logout_user(self, user_id):
        pass