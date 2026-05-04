class Activity:
    def __init__(
        self,
        name,
        category,
        season=None,
        suitable_for_children=None,
        id=None
    ):
        self.id = str(id) if id else None
        self.name = name
        self.category = category
        self.season = season
        self.suitable_for_children = suitable_for_children

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data.get("name"),
            category=data.get("category"),
            season=data.get("season"),
            suitable_for_children=data.get("suitable_for_children"),
            id=data.get("_id")
        )

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "season": self.season,
            "suitable_for_children": self.suitable_for_children
        }