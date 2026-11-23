from client import Client


class SubscriptionService:
    def __init__(self):
        self.__clients = {}

    def add_client(self, client: Client) -> bool:
        if not isinstance(client, Client):
            return False

        current_client_login = client.get_login()

        if current_client_login not in self.__clients:
            self.__clients[current_client_login] = client
            return True
        return False

    def get_clients_count(self) -> int:
        clients_count = len(self.__clients)

        return clients_count

    def get_client_subscribed(self) -> list[str]:
        client_subscribed = []

        for client in self.__clients.values():
            if client.is_subscribed():
                client_subscribed.append(client.get_login())

        return client_subscribed

    def get_beta_access_clients(self) -> list[str]:
        beta_access_clients = []

        for client in self.__clients.values():
            if client.has_beta_access():
                beta_access_clients.append(client.get_login())

        return beta_access_clients
