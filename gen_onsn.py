import os
import pymorphy3

morph = pymorphy3.MorphAnalyzer(lang='ru')
_full_names_cache = None

def set_full_names(names):
    """Устанавливает кэш полных имен из gennm.py"""
    global _full_names_cache
    _full_names_cache = names

def capitalize_words(text):
    if not text:
        return text
    words = text.split()
    return ' '.join(w[0].upper() + w[1:].lower() for w in words if w)

def generate(count):
    """Генерирует Фамилию и Имя (без отчества) на основе переданных полных имен.
    
    Формат: Фамилия Имя
    Пример: Иванов Иван
    """
    short_names = []
    
    if _full_names_cache is not None:
        full_names = _full_names_cache[:count]
        for full_name in full_names:
            parts = full_name.split()
            if len(parts) >= 2:
                last_name, first_name = parts[0], parts[1]
                short_name = f"{capitalize_words(last_name)} {capitalize_words(first_name)}"
                short_names.append(short_name)
            else:
                short_names.append(capitalize_words(full_name))
        
        while len(short_names) < count:
            short_names.append("Иванов Иван")
            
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
                if len(parts) >= 2:
                    last_name, first_name = parts[0], parts[1]
                    short_name = f"{capitalize_words(last_name)} {capitalize_words(first_name)}"
                    short_names.append(short_name)
                else:
                    short_names.append(capitalize_words(full_name))
    except:
        for i in range(count):
            short_names.append(f"Иванов Иван")
    
    return short_names