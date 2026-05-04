from database.mongo_connection import db
from domain.models.activity import Activity

class ActivityRepository:
    def __init__(self):
        self.collection = db.activity

    def get_all(self):
        return [Activity.from_dict(doc) for doc in self.collection.find()]

    def get_by_category(self, category):
        return [
            Activity.from_dict(doc)
            for doc in self.collection.find({"category": category})
        ]

    def create(self, activity):
        result = self.collection.insert_one(activity.to_dict())
        return str(result.inserted_id)