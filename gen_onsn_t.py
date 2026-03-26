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

def detect_gender_by_name(first_name):
    male_names = ['Александр', 'Алексей', 'Андрей', 'Борис', 'Владимир', 'Дмитрий', 'Евгений', 'Иван', 'Игорь', 'Михаил', 'Николай', 'Олег', 'Павел', 'Петр', 'Роман', 'Сергей', 'Юрий']
    female_names = ['Александра', 'Алена', 'Алина', 'Анна', 'Валентина', 'Валерия', 'Вера', 'Виктория', 'Галина', 'Дарья', 'Евгения', 'Екатерина', 'Елена', 'Ирина', 'Мария', 'Наталья', 'Ольга', 'Светлана', 'Татьяна']
    
    if first_name in male_names:
        return 'masc'
    elif first_name in female_names:
        return 'femn'
    
    if first_name.endswith('а') or first_name.endswith('я'):
        return 'femn'
    return 'masc'

def decline_name(last_name, first_name, case):
    gender = detect_gender_by_name(first_name)
    
    last_parse = morph.parse(last_name)[0]
    first_parse = morph.parse(first_name)[0]
    
    last_decl = last_parse.inflect({case, gender}) if gender else last_parse.inflect({case})
    first_decl = first_parse.inflect({case, gender}) if gender else first_parse.inflect({case})
    
    if last_decl and first_decl:
        return capitalize_words(f"{last_decl.word} {first_decl.word}")
    
    last_decl = last_parse.inflect({case})
    first_decl = first_parse.inflect({case})
    
    if last_decl and first_decl:
        return capitalize_words(f"{last_decl.word} {first_decl.word}")
    
    return capitalize_words(f"{last_name} {first_name}")

def generate(count):
    declined_names = []
    
    if _full_names_cache is not None:
        full_names = _full_names_cache[:count]
        for full_name in full_names:
            parts = full_name.split()
            if len(parts) >= 2:
                last_name, first_name = parts[0], parts[1]
                declined_names.append(decline_name(last_name, first_name, 'ablt'))
            else:
                declined_names.append(capitalize_words(full_name))
        
        while len(declined_names) < count:
            declined_names.append("Ивановым Иваном")
    
    return declined_names