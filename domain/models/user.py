class User:
    def __init__(self, id=None, name=None, email=None, password=None):
        self.id = id
        self.name = name
        self.email = email
        self.password = password

    # Ось цей метод обов'язково має бути тут, щоб репозиторій не падав!
    def to_dict(self):
        user_dict = {
            "name": self.name,
            "email": self.email,
            "password": self.password
        }
        if self.id:
            user_dict["_id"] = self.id
        return user_dict