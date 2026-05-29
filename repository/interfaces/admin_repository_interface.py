from abc import ABC, abstractmethod


class IAdminRepository(ABC):

    @abstractmethod
    def get_admin(self, login): pass

    @abstractmethod
    def validate(self, login, password): pass