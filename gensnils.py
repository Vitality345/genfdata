import random

def generate(count):
    """Генерирует корректные СНИЛС в одном из форматов:
    - XXX-XXX-XXX YY
    - XXXXXXXXX YY
    - XXX XXX XXX YY
    - XXXXXXXXXYY
    """
    snils_list = []
    
    # Возможные форматы
    formats = [
        'dash_space',      # XXX-XXX-XXX YY
        'continuous_space', # XXXXXXXXX YY
        'space_space',     # XXX XXX XXX YY
        'continuous'       # XXXXXXXXXYY
    ]
    
    for _ in range(count):
        # Генерируем первые 9 цифр
        while True:
            # Генерируем 9 цифр
            digits = [str(random.randint(0, 9)) for _ in range(9)]
            # Первая цифра не может быть 0
            if digits[0] == '0':
                digits[0] = str(random.randint(1, 9))
            
            # Проверка: не должно быть трех одинаковых цифр подряд
            has_triple = False
            for i in range(7):
                if digits[i] == digits[i+1] == digits[i+2]:
                    has_triple = True
                    break
            
            if not has_triple:
                break
        
        # Преобразуем в строку
        number_str = ''.join(digits)
        
        # Вычисляем контрольное число
        control_sum = 0
        for i, digit in enumerate(digits):
            control_sum += int(digit) * (9 - i)
        
        # Определяем контрольное число по правилам
        if control_sum < 100:
            control = control_sum
        elif control_sum == 100 or control_sum == 101:
            control = 0
        else:
            control = control_sum % 101
            if control == 100:
                control = 0
        
        # Форматируем контрольное число (всегда 2 цифры)
        control_str = str(control).zfill(2)
        
        # Выбираем случайный формат
        format_type = random.choice(formats)
        
        if format_type == 'dash_space':
            # Формат: XXX-XXX-XXX YY
            formatted = f"{number_str[:3]}-{number_str[3:6]}-{number_str[6:9]} {control_str}"
        elif format_type == 'continuous_space':
            # Формат: XXXXXXXXX YY
            formatted = f"{number_str} {control_str}"
        elif format_type == 'space_space':
            # Формат: XXX XXX XXX YY
            formatted = f"{number_str[:3]} {number_str[3:6]} {number_str[6:9]} {control_str}"
        else:  # format_type == 'continuous'
            # Формат: XXXXXXXXXYY
            formatted = f"{number_str}{control_str}"
        
        snils_list.append(formatted)
    
    return snils_list