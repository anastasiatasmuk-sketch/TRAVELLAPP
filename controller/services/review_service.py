from controller.services.interfaces.review_service_interface import IReviewService
from repository.interfaces.review_repository_interface import IReviewRepository
from repository.review_repository import ReviewRepository

class ReviewService (IReviewService):
    def __init__(self, review_repo: IReviewRepository):
        self.review_repo = review_repo

    def add_review(self, review_data):
        return self.review_repo.create(review_data)

    def delete_review(self, review_id):
        return self.review_repo.delete(review_id)