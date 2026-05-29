from abc import ABC, abstractmethod


class IUserRepository(ABC):

    @abstractmethod
    def create(self, user): pass

    @abstractmethod
    def get_by_email(self, email): pass

    @abstractmethod
    def delete(self, user_id): pass