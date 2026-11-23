from client import Client


class PremiumClient(Client):
    def __init__(self, login: str, password: str):
        super().__init__(login, password)

    def is_subscribed(self) -> bool:
        return True

    def has_beta_access(self) -> bool:
        return True
