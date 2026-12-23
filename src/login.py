from db.users import Users


class Login:
    def __init__(self):
        self.username = None
        self.password = None

    def login(self):
        self.username = input("Enter your username: ")
        self.password = input("Enter your password: ")
        if Users.authenticate(self.username, self.password):
            print(f"Welcome, {self.username}!")
        else:
            print("Invalid username or password.")
