from src.boots import Boots
from src.login import Login


def main():
    boot = Boots()
    boot.boot()
    login = Login()
    login.login()


if __name__ == "__main__":
    main()
