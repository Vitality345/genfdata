import os
import pymorphy3

morph = pymorphy3.MorphAnalyzer(lang='ru')
_full_names_cache = None

def set_full_names(names):
    global _full_names_cache
    _full_names_cache = names

def capitalize_words(text):
    if not text:
        return text
    words = text.split()
    return ' '.join(w[0].upper() + w[1:].lower() for w in words if w)

def detect_gender_by_middle(middle_name):
    if middle_name.endswith('вна') or middle_name.endswith('чна'):
        return 'femn'
    elif middle_name.endswith('ич') or middle_name.endswith('ыч'):
        return 'masc'
    return None

def decline_fio(last_name, first_name, middle_name, case):
    gender = detect_gender_by_middle(middle_name)
    
    last_parse = morph.parse(last_name)[0]
    first_parse = morph.parse(first_name)[0]
    middle_parse = morph.parse(middle_name)[0]
    
    last_decl = last_parse.inflect({case, gender}) if gender else last_parse.inflect({case})
    first_decl = first_parse.inflect({case, gender}) if gender else first_parse.inflect({case})
    middle_decl = middle_parse.inflect({case, gender}) if gender else middle_parse.inflect({case})
    
    if last_decl and first_decl and middle_decl:
        return (last_decl.word, first_decl.word, middle_decl.word)
    
    last_decl = last_parse.inflect({case})
    first_decl = first_parse.inflect({case})
    middle_decl = middle_parse.inflect({case})
    
    if last_decl and first_decl and middle_decl:
        return (last_decl.word, first_decl.word, middle_decl.word)
    
    return (last_name, first_name, middle_name)

def generate(count):
    short_names = []
    
    if _full_names_cache is not None:
        full_names = _full_names_cache[:count]
        for full_name in full_names:
            parts = full_name.split()
            if len(parts) == 3:
                last_name, first_name, middle_name = parts
                declined = decline_fio(last_name, first_name, middle_name, 'gent')
                last_name_decl, first_name_decl, middle_name_decl = declined
                # ИНИЦИАЛЫ В ВЕРХНЕМ РЕГИСТРЕ
                short_name = f"{capitalize_words(last_name_decl)} {first_name_decl[0].upper()}. {middle_name_decl[0].upper()}."
                short_names.append(short_name)
            else:
                short_names.append(capitalize_words(full_name))
        
        while len(short_names) < count:
            short_names.append("Иванова И. И.")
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
                    declined = decline_fio(last_name, first_name, middle_name, 'gent')
                    last_name_decl, first_name_decl, middle_name_decl = declined
                    short_name = f"{capitalize_words(last_name_decl)} {first_name_decl[0].upper()}. {middle_name_decl[0].upper()}."
                    short_names.append(short_name)
                else:
                    short_names.append(capitalize_words(full_name))
    except:
        for i in range(count):
            short_names.append(f"Иванова И. И.")
    
    return short_names