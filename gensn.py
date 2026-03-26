import os

_full_names_cache = None

def set_full_names(names):
    global _full_names_cache
    _full_names_cache = names

def capitalize_words(text):
    if not text:
        return text
    words = text.split()
    return ' '.join(w[0].upper() + w[1:].lower() for w in words if w)

def generate(count):
    short_names = []
    
    if _full_names_cache is not None:
        full_names = _full_names_cache[:count]
        for full_name in full_names:
            parts = full_name.split()
            if len(parts) == 3:
                last_name, first_name, middle_name = parts
                # ИНИЦИАЛЫ В ВЕРХНЕМ РЕГИСТРЕ
                short_name = f"{capitalize_words(last_name)} {first_name[0].upper()}. {middle_name[0].upper()}."
                short_names.append(short_name)
            else:
                short_names.append(capitalize_words(full_name))
        
        while len(short_names) < count:
            short_names.append("Иванов И. И.")
        return short_names
    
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
                    short_name = f"{capitalize_words(last_name)} {first_name[0].upper()}. {middle_name[0].upper()}."
                    short_names.append(short_name)
                else:
                    short_names.append(capitalize_words(full_name))
    except:
        for i in range(count):
            short_names.append(f"Иванов И. И.")
    
    return short_names