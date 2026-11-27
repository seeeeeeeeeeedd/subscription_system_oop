from free_client import FreeClient
from standard_client import StandardClient
from premium_client import PremiumClient
from subscription_service import SubscriptionService

UNKNOWN_COMMAND_MESSAGE = 'Неизвестная команда. Попробуйте снова'
LOGIN_TAKEN_MESSAGE = 'Клиент с таким логином уже существует'
CLIENT_ADDED_MESSAGE = 'Клиент успешно зарегистрирован'
EMPTY_VALUE_MESSAGE = 'Значение не может быть пустым'
EMPTY_LIST_MESSAGE = 'Список клиентов пуст'

commands = {
    '1': 'Зарегистрировать клиента',
    '2': 'Показать общее количество клиентов',
    '3': 'Показать подписанных клиентов',
    '4': 'Показать клиентов с бета-доступом',
    '5': 'Выйти из программы'
}

REGISTER_COMMAND, COUNT_COMMAND, SUBSCRIBED_COMMAND, BETA_COMMAND, EXIT_COMMAND = commands.keys()

client_types_titles = {
    '1': 'Бесплатный',
    '2': 'Стандартный',
    '3': 'Премиальный'
}

FREE_TARIFF_COMMAND, STANDARD_TARIFF_COMMAND, PREMIUM_TARIFF_COMMAND = client_types_titles.keys()

service = SubscriptionService()


def print_commands() -> None:
    for number, command in commands.items():
        print(f'{number}: {command}')


def print_client_types() -> None:
    for number, title in client_types_titles.items():
        print(f'{number}: {title}')


def input_required(prompt: str) -> str:
    user_input = input(prompt).strip()

    while not user_input:
        print(EMPTY_VALUE_MESSAGE)
        user_input = input(prompt).strip()

    return user_input


def register_client() -> None:
    print_client_types()
    client_type_number = input('Выберите тип клиента и укажите его номер: ').strip()

    if client_type_number == FREE_TARIFF_COMMAND:
        client_class = FreeClient
    elif client_type_number == STANDARD_TARIFF_COMMAND:
        client_class = StandardClient
    elif client_type_number == PREMIUM_TARIFF_COMMAND:
        client_class = PremiumClient
    else:
        print(UNKNOWN_COMMAND_MESSAGE)

        return

    user_login = input_required('Введите логин: ')
    user_password = input_required('Введите пароль: ')

    try:
        client = client_class(user_login, user_password)
    except ValueError as error:
        print(error)
        return

    if service.add_client(client):
        print(CLIENT_ADDED_MESSAGE)
    else:
        print(LOGIN_TAKEN_MESSAGE)


is_program_running = True

while is_program_running:
    print()
    print_commands()
    user_command_number = input('Выберите действие и укажите его номер: ').strip()

    if user_command_number in commands:
        if user_command_number == REGISTER_COMMAND:
            register_client()
        elif user_command_number == COUNT_COMMAND:
            clients_count = service.get_clients_count()
            print(f'Всего клиентов: {clients_count}')
        elif user_command_number == SUBSCRIBED_COMMAND:
            clients_subscribed = service.get_client_subscribed()
            if not clients_subscribed:
                print(EMPTY_LIST_MESSAGE)
            for client in clients_subscribed:
                print(f'Подписанный клиент: {client}')
        elif user_command_number == BETA_COMMAND:
            beta_access_clients = service.get_beta_access_clients()
            if not beta_access_clients:
                print(EMPTY_LIST_MESSAGE)
            for client in beta_access_clients:
                print(f'Клиенты с бета-доступом: {client}')
        elif user_command_number == EXIT_COMMAND:
            print('Выход из программы')
            is_program_running = False
    else:
        print(UNKNOWN_COMMAND_MESSAGE)
