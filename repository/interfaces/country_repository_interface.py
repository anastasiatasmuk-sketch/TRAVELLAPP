from abc import ABC, abstractmethod

class ICountryRepository(ABC):

    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def get_by_name(self, name): pass

    @abstractmethod
    def create(self, country): pass