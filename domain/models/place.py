class Place:
    def __init__(self, id, name, country, type, season, budget_min, budget_max, 
                 duration_days, person, family_friendly, rating, image_url, history):
        self.id = id
        self.name = name
        self.country = country
        self.type = type
        self.season = season
        self.budget_min = budget_min
        self.budget_max = budget_max
        self.duration_days = duration_days
        self.person = person
        self.family_friendly = family_friendly
        self.rating = rating
        self.image_url = image_url
        self.history = history

    @staticmethod
    def from_dict(data):
        return Place(
            id=str(data.get("_id")),
            name=data.get("name"),
            country=data.get("country"),
            type=data.get("type"),
            season=data.get("season"),
            budget_min=data.get("budget_min"),
            budget_max=data.get("budget_max"),
            duration_days=data.get("duration_days"),
            person=data.get("person"),
            family_friendly=data.get("family_friendly"),
            rating=data.get("rating"),
            image_url=data.get("image_url"),
            history=data.get("history")
        )

    def to_dict(self):
        # Цей метод потрібен для запису в MongoDB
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
            "rating": self.rating,
            "image_url": self.image_url,
            "history": self.history
        }