from abc import ABC, abstractmethod

class IReviewService(ABC):

    @abstractmethod
    def add_review(self, review_data):
        pass

    @abstractmethod
    def delete_review(self, review_id):
        pass