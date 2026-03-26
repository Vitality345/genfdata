import json
import importlib
import sys
from collections import OrderedDict

def load_config(config_path):
    """Загружает конфигурацию из .json файла с сохранением порядка."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=OrderedDict)

def generate_data(module_name, count):
    """Импортирует модуль и вызывает его функцию generate с заданным количеством."""
    module = importlib.import_module(module_name.replace('.py', ''))
    if hasattr(module, 'generate') and callable(getattr(module, 'generate')):
        return module.generate(count)
    else:
        raise AttributeError(f"Модуль {module_name} не содержит функции generate")

def main():
    if len(sys.argv) != 2:
        print("Использование: python genfdata.py <количество>")
        sys.exit(1)

    try:
        count = int(sys.argv[1])
    except ValueError:
        print("Ошибка: количество должно быть целым числом.")
        sys.exit(1)

    config = load_config('config.json')
    results = {}
    
    # Список модулей, которым нужны данные person (все ключи, которые зависят от person)
    person_dependent = [
        'person_r',
        'person_d',
        'person_v',
        'person_t',
        'person_p',
        'only_name_surname',
        'only_name_surname_r',
        'only_name_surname_d',
        'only_name_surname_v',
        'only_name_surname_t',
        'only_name_surname_p',
        'reverse_name_surname',
        'reverse_name_surname_r',
        'reverse_name_surname_d',
        'reverse_name_surname_v',
        'reverse_name_surname_t',
        'reverse_name_surname_p',
        'person_short',
        'person_short_r',
        'person_short_d',
        'person_short_v',
        'person_short_t',
        'person_short_p'
    ]
    
    # Сначала выполняем все независимые модули
    for key, module_path in config.items():
        if not module_path.endswith('.py') or key.startswith('_'):
            continue
            
        module_name = module_path[:-3]
        
        # Пропускаем зависимые модули - их обработаем позже
        if key in person_dependent:
            continue
            
        try:
            results[key] = generate_data(module_name, count)
        except Exception:
            pass
    
    # Генерируем person (он нужен для зависимых модулей)
    if 'person' in config:
        try:
            person_module = importlib.import_module('gennm')
            results['person'] = person_module.generate(count)
        except Exception:
            pass
    
    # Теперь обрабатываем зависимые модули, передавая им данные person
    for key in person_dependent:
        if key in config and key not in results:
            module_path = config[key]
            if not module_path.endswith('.py'):
                continue
                
            module_name = module_path[:-3]
            try:
                # Импортируем модуль
                dep_module = importlib.import_module(module_name)
                # Передаем ему данные person
                if hasattr(dep_module, 'set_full_names') and 'person' in results:
                    dep_module.set_full_names(results['person'])
                # Генерируем данные
                results[key] = dep_module.generate(count)
            except Exception:
                pass

    # Сохраняем все результаты в файлы
    import os
    os.makedirs('data', exist_ok=True)
    
    for key, data in results.items():
        filename = os.path.join('data', f"{key}.txt")
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for item in data:
                    f.write(str(item) + '\n')
        except Exception:
            pass

if __name__ == "__main__":
    main()