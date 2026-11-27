from abc import ABC, abstractmethod


class Client(ABC):
    def __init__(self, login: str, password: str):
        if not login:
            raise ValueError('Логин не может быть пустым')
        if not password:
            raise ValueError('Пароль не может быть пустым')

        self.__login = login
        self.__password = password

    def get_login(self) -> str:
        return self.__login

    def has_beta_access(self) -> bool:
        return False

    @abstractmethod
    def is_subscribed(self) -> bool:
        pass
