import random
from faker import Faker

def generate(count):
    """Генерирует случайные номера телефонов.
    
    Поддерживаемые форматы:
    - 11-значные мобильные номера (Faker) в различных форматах
    - 7-значные городские номера (ручная генерация)
    
    Распределение: 70% - 11-значные, 30% - 7-значные
    """
    phone_list = []
    fake = Faker('ru_RU')
    
    # Возможные форматы для 7-значных номеров
    formats_7 = [
        'continuous',           # XXXXXXX
        'dash_three_two_two',   # XXX-XX-XX
        'dash_three_four',      # XXX-XXXX
        'spaces_three_two_two', # XXX XX XX
        'spaces_three_four'     # XXX XXXX
    ]
    
    for _ in range(count):
        # 70% - 11-значные мобильные, 30% - 7-значные городские
        if random.random() < 0.7:
            # Faker генерирует 11-значный номер в случайном формате
            phone = fake.phone_number()
            phone_list.append(phone)
        else:
            # Генерируем 7-значный городской номер
            # Первая цифра не может быть 0
            first_digit = str(random.randint(1, 9))
            remaining_digits = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            number = first_digit + remaining_digits
            
            # Выбираем случайный формат
            format_type = random.choice(formats_7)
            
            if format_type == 'continuous':
                # XXXXXXX
                formatted = number
            
            elif format_type == 'dash_three_two_two':
                # XXX-XX-XX
                formatted = f"{number[:3]}-{number[3:5]}-{number[5:]}"
            
            elif format_type == 'dash_three_four':
                # XXX-XXXX
                formatted = f"{number[:3]}-{number[3:]}"
            
            elif format_type == 'spaces_three_two_two':
                # XXX XX XX
                formatted = f"{number[:3]} {number[3:5]} {number[5:]}"
            
            else:  # format_type == 'spaces_three_four'
                # XXX XXXX
                formatted = f"{number[:3]} {number[3:]}"
            
            phone_list.append(formatted)
    
    return phone_list