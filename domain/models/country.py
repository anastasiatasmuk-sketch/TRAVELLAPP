class Country:
    def __init__(
        self,
        name,
        continent,
        currency,
        visa_required,
        language,
        best_season,
        id=None
    ):
        self.id = str(id) if id else None
        self.name = name
        self.continent = continent
        self.currency = currency
        self.visa_required = bool(visa_required)
        self.language = language or []
        self.best_season = best_season or []

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data.get("name"),
            continent=data.get("continent"),
            currency=data.get("currency"),
            visa_required=data.get("visa_required"),
            language=data.get("language"),
            best_season=data.get("best_season"),
            id=data.get("_id")
        )

    def to_dict(self):
        return {
            "name": self.name,
            "continent": self.continent,
            "currency": self.currency,
            "visa_required": self.visa_required,
            "language": self.language,
            "best_season": self.best_season
        }