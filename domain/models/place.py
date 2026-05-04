class Place:
    def __init__(
        self,
        name,
        country,
        type,
        season,
        budget_min,
        budget_max,
        duration_days,
        person,
        family_friendly,
        accommodation=None,
        rating=0.0,
        id=None
    ):
        self.accommodation = accommodation or []  # пустий список, якщо None
        self.id = str(id) if id else None
        self.name = name
        self.country = country
        self.type = type
        self.season = season
        self.budget_min = int(budget_min)
        self.budget_max = int(budget_max)
        self.duration_days = int(duration_days)
        self.person = int(person or 0)
        self.family_friendly = bool(family_friendly)
        self.accommodation = accommodation or []
        self.rating = float(rating)

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data.get("name"),
            country=data.get("country"),
            type=data.get("type"),
            season=data.get("season"),
            budget_min=data.get("budget_min"),
            budget_max=data.get("budget_max"),
            duration_days=data.get("duration_days"),
            person=data.get("person"),
            family_friendly=data.get("family_friendly"),
            accommodation=data.get("accommodation"),
            id=data.get("_id"),
            rating=data.get("rating", 0.0)
        )

    def to_dict(self):
        return {
            "name": self.name,
            "country": self.country,
            "type": self.type,
            "season": self.season,
            "budget_min": self.budget_min,
            "budget_max": self.budget_max,
            "duration_days": self.duration_days,
            "person": self.person,
            "family_friendly": self.family_friendly,
            "accommodation": self.accommodation,
            "rating": self.rating
        }