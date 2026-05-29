from abc import ABC, abstractmethod

class IActivityRepository(ABC):

    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def get_by_category(self, category): pass

    @abstractmethod
    def create(self, activity): pass