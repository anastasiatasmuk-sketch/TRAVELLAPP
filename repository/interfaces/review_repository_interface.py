from abc import ABC, abstractmethod

class IReviewRepository(ABC):

    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def create(self, review): pass

    @abstractmethod
    def delete(self, review_id): pass