import os

# Глобальная переменная для хранения полных имен
_full_names_cache = None

def set_full_names(names):
    """Устанавливает кэш полных имен из gennm.py"""
    global _full_names_cache
    _full_names_cache = names

def generate(count):
    """Генерирует Имя Отчество Фамилия на основе переданных полных имен.
    
    Формат: Имя Отчество Фамилия
    Пример: Иван Иванович Иванов
    """
    short_names = []
    
    # Используем кэш, если он есть
    if _full_names_cache is not None:
        full_names = _full_names_cache[:count]
        for full_name in full_names:
            parts = full_name.split()
            if len(parts) == 3:
                last_name, first_name, middle_name = parts
                short_name = f"{first_name} {middle_name} {last_name}"
                short_names.append(short_name)
            elif len(parts) == 2:
                last_name, first_name = parts
                short_name = f"{first_name} {last_name}"
                short_names.append(short_name)
            else:
                short_names.append(full_name)
        
        # Если в кэше меньше записей, чем нужно
        while len(short_names) < count:
            short_names.append("Иван Иванович Иванов")
            
        return short_names
    
    # Если кэша нет, пробуем читать из файла (как запасной вариант)
    person_file = os.path.join('data', 'person.txt')
    try:
        with open(person_file, 'r', encoding='utf-8') as f:
            full_names = f.readlines()
        
        full_names = full_names[:count]
        for full_name in full_names:
            full_name = full_name.strip()
            if full_name:
                parts = full_name.split()
                if len(parts) == 3:
                    last_name, first_name, middle_name = parts
                    short_name = f"{first_name} {middle_name} {last_name}"
                    short_names.append(short_name)
                elif len(parts) == 2:
                    last_name, first_name = parts
                    short_name = f"{first_name} {last_name}"
                    short_names.append(short_name)
                else:
                    short_names.append(full_name)
    except:
        # Если ничего не работает, заглушки
        for i in range(count):
            short_names.append(f"Иван Иванович Иванов")
    
    return short_names