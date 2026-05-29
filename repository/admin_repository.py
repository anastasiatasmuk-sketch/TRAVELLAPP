from repository.interfaces.admin_repository_interface import IAdminRepository

class AdminRepository(IAdminRepository):
    def __init__(self, db):
        self.collection = db["admin"]

    def get_admin(self, login):
        return self.collection.find_one({"login": login})

    def validate(self, login, password):
        admin = self.get_admin(login)
        return admin and admin.get("password") == password