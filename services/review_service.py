from domain.models.review import Review

class ReviewService:
    def __init__(self, review_repo):
        self.review_repo = review_repo

    def add_review(self, data):
        # 1. Перетворюємо словник у об'єкт класу Review
        new_review = Review.from_dict(data)
        
        # 2. Тепер у new_review Є метод .to_dict()
        return self.review_repo.create(new_review)