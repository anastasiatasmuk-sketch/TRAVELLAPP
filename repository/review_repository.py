from bson import ObjectId
from domain.models.review import Review 
from repository.interfaces.review_repository_interface import IReviewRepository

class ReviewRepository(IReviewRepository):
    def __init__(self, db):
        self.collection = db["review"]

    def get_all(self):
        return [Review.from_dict(doc) for doc in self.collection.find()]

    def get_by_place(self, place_name):
        return [Review.from_dict(doc) for doc in self.collection.find({"place_name": place_name})]

    def create(self, review):
        result = self.collection.insert_one(review.to_dict())
        return str(result.inserted_id)

    def delete(self, review_id):
        self.collection.delete_one({"_id": ObjectId(review_id)})