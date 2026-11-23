from abc import ABC, abstractmethod


class Client(ABC):
    def __init__(self, login: str, password: str):
        self.__login = login
        self.__password = password

    def get_login(self) -> str:
        return self.__login

    def has_beta_access(self) -> bool:
        return False

    @abstractmethod
    def is_subscribed(self) -> bool:
        pass
