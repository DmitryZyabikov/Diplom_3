import random
import string


def generate_email():
    """Генерирует случайный email."""
    unique_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{unique_str}@example.com"


def generate_password(length=10):
    """Генерирует случайный пароль."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def generate_name():
    """Генерирует случайное имя."""
    names = ["Иван", "Пётр", "Алексей", "Дмитрий", "Николай", "Сергей"]
    return random.choice(names)