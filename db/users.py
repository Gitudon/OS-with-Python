users = {"root": "root!"}


class Users:
    @staticmethod
    def authenticate(username, password):
        if username in users and users[username] == password:
            return True
        return False
