from client import Client


class StandardClient(Client):
    def __init__(self, login: str, password: str):
        super().__init__(login, password)

    def is_subscribed(self) -> bool:
        return True
