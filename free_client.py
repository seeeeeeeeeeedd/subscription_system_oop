from client import Client


class FreeClient(Client):
    def __init__(self, login: str, password: str):
        super().__init__(login, password)

    def is_subscribed(self) -> bool:
        return False
