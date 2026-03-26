import random

def generate(count):
    """Генерирует случайные номера паспортов в различных форматах."""
    passport_list = []
    
    # Форматы для случайного выбора
    formats = [
        'words',      # "серия 9999 номер 999999"
        'space',      # "12 34 567890"
        'continuous', # "1234567890"
        'split'       # "1234 567890"
    ]
    
    for _ in range(count):
        # Генерируем серию (4 цифры) и номер (6 цифр)
        series = ''.join([str(random.randint(0, 9)) for _ in range(4)])
        number = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        
        # Случайно выбираем формат
        format_type = random.choice(formats)
        
        if format_type == 'words':
            # "серия 9999 номер 999999"
            formatted = f"серия {series} номер {number}"
        
        elif format_type == 'space':
            # "12 34 567890"
            formatted = f"{series[:2]} {series[2:4]} {number}"
        
        elif format_type == 'continuous':
            # "1234567890"
            formatted = series + number
        
        else:  # 'split'
            # "1234 567890"
            formatted = f"{series} {number}"
        
        passport_list.append(formatted)
    
    return passport_list