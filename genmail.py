from faker import Faker
import random

fake = Faker('ru_RU')

def generate(count):
    """Генерирует случайные email адреса."""
    email_list = []
    for _ in range(count):
        email_list.append(fake.ascii_email())
    return email_list
