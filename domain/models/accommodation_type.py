class AccommodationType:
    def __init__(
        self,
        _type,
        description,
        average_price_per_night,
        id=None
    ):
        self.id = str(id) if id else None
        self._type = _type
        self.description = description
        self.average_price_per_night = int(average_price_per_night)

    @classmethod
    def from_dict(cls, data):
        return cls(
            _type=data.get("type"),
            description=data.get("description"),
            average_price_per_night=data.get("average_price_per_night"),
            id=data.get("_id")
        )

    def to_dict(self):
        return {
            "type": self._type,
            "description": self.description,
            "average_price_per_night": self.average_price_per_night
        }