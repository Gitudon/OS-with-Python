from db.users import *


class Login:
    def __init__(self):
        self.username = None
        self.password = None

    def authenticate(username, password):
        if username in users and users[username] == password:
            return True
        return False

    def login(self):
        self.username = input("Enter your username: ")
        self.password = input("Enter your password: ")
        if self.authenticate(self.username, self.password):
            print(f"Welcome, {self.username}!")
        else:
            print("Invalid username or password.")
