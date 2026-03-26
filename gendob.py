from faker import Faker
import random
from datetime import datetime

fake = Faker('ru_RU')

def generate(count):
    """Генерирует случайные даты рождения в различных форматах."""
    dob_list = []
    
    # Список форматов для случайного выбора
    date_formats = [
        '%d.%m.%Y',           # 21.08.2003
        '%d.%m',              # 21.08
        '%m.%Y',              # 08.2003
        '%d %B %Y года',      # 21 августа 2003 года
        '%d %B',              # 21 августа
        '%B %Y',              # август 2003
        '%Y.%m.%d',           # 2003.08.21
        '%Y.%m'               # 2003.08
    ]
    
    for _ in range(count):
        # Генерируем дату рождения
        birth_date = fake.date_of_birth(minimum_age=18, maximum_age=90)
        
        # Случайно выбираем формат
        format_choice = random.choice(date_formats)
        
        # Форматируем дату согласно выбранному формату
        formatted_date = birth_date.strftime(format_choice)
        
        # Для форматов с названием месяца на русском заменяем английское название
        if '%B' in format_choice:
            month_names = {
                'January': 'января', 'February': 'февраля', 'March': 'марта',
                'April': 'апреля', 'May': 'мая', 'June': 'июня',
                'July': 'июля', 'August': 'августа', 'September': 'сентября',
                'October': 'октября', 'November': 'ноября', 'December': 'декабря'
            }
            # Разбиваем строку и заменяем месяц
            parts = formatted_date.split()
            for i, part in enumerate(parts):
                if part in month_names:
                    parts[i] = month_names[part]
            formatted_date = ' '.join(parts)
        
        dob_list.append(formatted_date)
    
    return dob_list