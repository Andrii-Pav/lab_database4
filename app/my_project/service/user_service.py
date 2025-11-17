from app.my_project.dao.user_dao import UserDAO

class UserService:

    def __init__(self):
        self.user_dao = UserDAO()

    def get_all_users(self):
        return self.user_dao.find_all()


    def get_user_by_id(self, user_id):
        return self.user_dao.find_by_id(user_id)

    def create_user(self, user_data):
        created_user_id = self.user_dao.create(user_data)
        if created_user_id:
            return self.user_dao.find_by_id(created_user_id)
        return None

    def update_user(self, user_id, user_data):
        rows_affected = self.user_dao.update(user_id, user_data)
        if rows_affected > 0:
            return self.user_dao.find_by_id(user_id)
        return None
        
    def delete_user(self, user_id):
        rows_affected = self.user_dao.delete(user_id)
        return rows_affected > 0