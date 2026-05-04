class Review:
    def __init__(
        self,
        place_name,
        rating,
        comment,
        advice,
        recommended_for_family,
        id=None
    ):
        self.id = str(id) if id else None
        self.place_name = place_name
        self.rating = int(rating)
        self.comment = comment
        self.advice = advice
        self.recommended_for_family = bool(recommended_for_family)

    @classmethod
    def from_dict(cls, data):
        return cls(
            place_name=data.get("place_name"),
            rating=data.get("rating"),
            comment=data.get("comment"),
            advice=data.get("advice"),
            recommended_for_family=data.get("recommended_for_family"),
            id=data.get("_id")
        )

    def to_dict(self):
        return {
            "place_name": self.place_name,
            "rating": self.rating,
            "comment": self.comment,
            "advice": self.advice,
            "recommended_for_family": self.recommended_for_family
        }