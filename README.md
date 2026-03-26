# Генератор тестовых данных (genfdata)

## 📋 Оглавление
1. [Описание проекта](#описание-проекта)
2. [Требования к системе](#требования-к-системе)
3. [Структура проекта](#структура-проекта)
4. [Установка](#установка)
   - [Debian/Ubuntu](#debianubuntu)
   - [Arch Linux/Manjaro](#arch-linuxmanjaro)
   - [Windows](#windows)
5. [Использование](#использование)
6. [Модули и их назначение](#модули-и-их-назначение)
7. [Как добавить новый модуль](#как-добавить-новый-модуль)
8. [Конфигурация config.json](#конфигурация-configjson)
9. [Устранение проблем](#устранение-проблем)
10. [Разработка и отладка](#разработка-и-отладка)

---

## 🎯 Описание проекта

**genfdata** — это мощный и гибкий генератор тестовых данных на Python. Программа создаёт реалистичные наборы данных для тестирования баз данных, API, веб-приложений и других систем.

### Что умеет генерировать:
- **Персональные данные**: ФИО в разных падежах (именительный, родительный, дательный, винительный, творительный, предложный)
- **Сокращённые ФИО**: Иванов И. И.
- **Контакты**: телефоны (городские и мобильные), email
- **Документы**: паспорта, СНИЛС, ИНН (физлиц и юрлиц)
- **Адреса**: в разных форматах (полные, краткие, с индексом)
- **Организации**: названия юрлиц (ООО, ЗАО, ОАО), ИНН юрлиц
- **Даты рождения**: в разных форматах

### Особенности:
- Модульная архитектура — легко добавлять новые типы данных
- Кросс-платформенность — работает на Windows, Linux, macOS
- Поддержка русской локализации (падежи, склонения)
- Настраиваемая конфигурация через JSON
- Пакетная генерация любого количества записей

---

## 💻 Требования к системе

- **Python**: версия 3.8 или выше
- **Операционная система**: Windows 10/11, Linux (любой дистрибутив), macOS
- **Оперативная память**: от 512 МБ (зависит от количества генерируемых записей)
- **Место на диске**: от 100 МБ (с учётом виртуального окружения)

---

## 📁 Структура проекта

```
genfdata/
├── genfdata.py                 # Главный скрипт, orchestrator
├── config.json                 # Конфигурация модулей
├── requirements.txt            # Зависимости Python
├── check_setup.py              # Скрипт проверки установки
├── README.md                   # Документация
├── simplreadme.md              # Краткая инструкция (дополнительно)
│
├── gennm.py                     # Генерация исходных ФИО (номинатив)
├── gennm_r.py                   # Родительный падеж
├── gennm_d.py                   # Дательный падеж
├── gennm_v.py                   # Винительный падеж
├── gennm_t.py                   # Творительный падеж
├── gennm_p.py                   # Предложный падеж
├── gensn.py                     # Сокращённые ФИО
│
├── genph.py                      # Телефоны
├── genmail.py                    # Email
├── genpass.py                    # Паспорта
├── gensnils.py                   # СНИЛС
├── gentpers.py                   # ИНН физлиц
├── gentcorp.py                   # ИНН юрлиц
├── gencorpn.py                   # Названия организаций
├── genaddr.py                    # Адреса
├── gendob.py                     # Даты рождения
│
├── data/                         # Сгенерированные файлы
│   ├── person.txt
│   ├── person_r.txt
│   ├── person_d.txt
│   ├── ...
│   └── adress.txt
│
├── __pycache__/                  # Кэш Python (авто)
└── venv/                          # Виртуальное окружение (после установки)
```

---

## 🔧 Установка

### Общий порядок для всех ОС:
1. Установить Python
2. Создать виртуальное окружение
3. Установить зависимости
4. Проверить установку

---

### 🐧 Debian/Ubuntu (и другие Debian-based)

#### 1. Установка Python и необходимых пакетов
```bash
# Обновление списка пакетов
sudo apt update

# Установка Python, pip и venv
sudo apt install python3 python3-pip python3-venv -y

# Установка дополнительных утилит (опционально)
sudo apt install git curl wget -y
```

#### 2. Клонирование проекта (если есть репозиторий) или копирование файлов
```bash
git clone <url-репозитория>
cd genfdata
```
*Если файлы уже есть — просто перейдите в папку проекта*

#### 3. Создание и активация виртуального окружения
```bash
# Создание виртуального окружения
python3 -m venv venv

# Активация
source venv/bin/activate
```

#### 4. Установка зависимостей
```bash
# Обновление pip
pip install --upgrade pip

# Установка из requirements.txt
pip install -r requirements.txt

# Или вручную:
pip install faker pymorphy3 pymorphy3-dicts-ru
```

#### 5. Проверка установки
```bash
# Проверка версий
python --version
pip list | grep -E "faker|pymorphy3"

# Запуск скрипта проверки
python check_setup.py
```

#### 6. Настройка прав (если нужно)
```bash
# Даем права на выполнение
chmod +x *.py

# Создаём папку для данных, если её нет
mkdir -p data
chmod 755 data
```

---

### 🐉 Arch Linux / Manjaro / EndeavourOS

#### 1. Установка Python
```bash
# Обновление системы
sudo pacman -Syu

# Установка Python и pip
sudo pacman -S python python-pip

# Установка base-devel для компиляции (если понадобится)
sudo pacman -S base-devel
```

#### 2. Клонирование проекта
```bash
git clone <url-репозитория>
cd genfdata
```

#### 3. Создание и активация виртуального окружения
```bash
# Создание
python -m venv venv

# Активация
source venv/bin/activate
```

#### 4. Установка зависимостей
```bash
# Обновление pip
pip install --upgrade pip

# Установка
pip install -r requirements.txt
```

#### 5. Проверка
```bash
python check_setup.py
```

---

### 🪟 Windows

#### Способ 1: Установка через официальный установщик (рекомендуется)

1. **Скачайте Python** с [официального сайта](https://www.python.org/downloads/)
2. **Запустите установщик**
3. **ВАЖНО**: Отметьте галочку **"Add Python to PATH"**
4. Нажмите **"Install Now"**

#### Способ 2: Установка через winget (Windows 10/11)
```powershell
# Поиск доступных версий
winget search python

# Установка Python 3.11
winget install Python.Python.3.11
```

#### Способ 3: Установка через Chocolatey
```powershell
# Установка Chocolatey (если не установлен)
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Установка Python
choco install python -y
```

#### После установки Python:

**В командной строке (cmd):**
```cmd
cd C:\путь\к\проекту\genfdata
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
python check_setup.py
```

**В PowerShell:**
```powershell
cd C:\путь\к\проекту\genfdata
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check_setup.py
```

*Если в PowerShell ошибка выполнения скриптов:*
```powershell
# Запустите PowerShell от администратора
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
# Затем повторите активацию
```

---

## 🚀 Использование

### Базовый запуск
```bash
# Активируйте виртуальное окружение (если ещё не активировано)
# Linux:
source venv/bin/activate
# Windows (cmd):
venv\Scripts\activate.bat
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# Запустите генератор с указанием количества записей
python genfdata.py 100
```

### Что произойдёт:
1. Программа прочитает `config.json`
2. Сгенерирует указанное количество записей для каждого модуля
3. Сохранит результаты в папку `data/` в виде текстовых файлов
4. Имена файлов соответствуют ключам из конфига (например, `person.txt`, `phone.txt`)

### Пример результата:
После выполнения команды `python genfdata.py 10` в папке `data/` появятся:
- `person.txt` — 10 полных ФИО
- `person_r.txt` — 10 ФИО в родительном падеже
- `person_short.txt` — 10 сокращённых ФИО
- `phone.txt` — 10 номеров телефонов
- и так далее...

### Просмотр результатов
```bash
# Linux
cat data/person.txt

# Windows
type data\person.txt
```

---

## 📦 Модули и их назначение

### Основные модули (генерируют независимые данные)

| Модуль | Файл | Назначение | Пример вывода |
|--------|------|------------|---------------|
| person | `gennm.py` | Полные ФИО (именительный падеж) | `Иванов Иван Иванович` |
| phone | `genph.py` | Номера телефонов | `+7-123-456-78-90` |
| corporation | `gencorpn.py` | Названия организаций | `ООО "Ромашка"` |
| corp_tin | `gentcorp.py` | ИНН юрлиц (10 цифр) | `1234567890` |
| pers_tin | `gentpers.py` | ИНН физлиц (12 цифр) | `123456789012` |
| snils | `gensnils.py` | СНИЛС | `123-456-789 01` |
| passport | `genpass.py` | Паспортные данные | `серия 1234 номер 567890` |
| email | `genmail.py` | Email адреса | `ivanov@mail.ru` |
| birthdate | `gendob.py` | Даты рождения | `15.05.1985` |
| adress | `genaddr.py` | Адреса | `г. Москва, ул. Ленина, д. 10` |

### Зависимые модули (используют данные из person)

| Модуль | Файл | Падеж | Пример вывода |
|--------|------|-------|---------------|
| person_r | `gennm_r.py` | Родительный (кого?) | `Иванова Ивана Ивановича` |
| person_d | `gennm_d.py` | Дательный (кому?) | `Иванову Ивану Ивановичу` |
| person_v | `gennm_v.py` | Винительный (кого?) | `Иванова Ивана Ивановича` |
| person_t | `gennm_t.py` | Творительный (кем?) | `Ивановым Иваном Ивановичем` |
| person_p | `gennm_p.py` | Предложный (о ком?) | `Иванове Иване Ивановиче` |
| person_short | `gensn.py` | Сокращённые ФИО | `Иванов И. И.` |

---

## ➕ Как добавить новый модуль

### Пошаговая инструкция

#### Шаг 1. Создайте файл модуля
Создайте файл с именем `genимя.py` (например, `gencar.py` для генерации марок автомобилей).

#### Шаг 2. Напишите код модуля
Минимальная структура модуля:

```python
# gencar.py

def generate(count):
    """
    Генерирует список из 'count' элементов.
    
    Аргументы:
        count (int): количество элементов для генерации
        
    Возвращает:
        list: список сгенерированных строк
    """
    cars = []
    for i in range(count):
        # Ваша логика генерации
        cars.append(f"Автомобиль {i+1}")
    return cars
```

#### Пример более реалистичного модуля:
```python
# gencar.py
import random

def generate(count):
    brands = ['Toyota', 'BMW', 'Audi', 'Lada', 'Kia']
    models = ['Camry', 'X5', 'A6', 'Vesta', 'Rio']
    years = [2020, 2021, 2022, 2023, 2024]
    
    cars = []
    for _ in range(count):
        brand = random.choice(brands)
        model = random.choice(models)
        year = random.choice(years)
        cars.append(f"{brand} {model}, {year} г.")
    
    return cars
```

#### Шаг 3. Добавьте модуль в config.json
Откройте `config.json` и добавьте новую запись:

```json
{
    "_comment": "Существующие модули...",
    "person": "gennm.py",
    "phone": "genph.py",
    "car": "gencar.py",  # <-- Ваш новый модуль
    // ... остальные модули
}
```

**Важно:** Соблюдайте JSON-синтаксис:
- Ключи в кавычках: `"car"`
- Значения — имена файлов: `"gencar.py"`
- После последней записи запятую ставить НЕ нужно

#### Шаг 4. Запустите генерацию
```bash
python genfdata.py 10
```

В папке `data/` появится файл `car.txt` с вашими данными.

### Если ваш модуль зависит от других данных

Например, если вам нужно генерировать номера автомобилей на основе ФИО владельцев:

```python
# gencar.py

_full_names_cache = None  # Глобальная переменная для данных

def set_full_names(names):
    """Устанавливает кэш полных имен (вызывается автоматически из genfdata.py)"""
    global _full_names_cache
    _full_names_cache = names

def generate(count):
    plates = []
    
    if _full_names_cache is not None:
        # Используем имена владельцев
        owners = _full_names_cache[:count]
        for owner in owners:
            # Ваша логика
            plates.append(f"А123ВВ | {owner}")
    else:
        # Заглушки, если данных нет
        for i in range(count):
            plates.append(f"А{i:03d}ВВ")
    
    return plates
```

В `config.json` такой модуль должен идти **после** модуля `person`, от которого он зависит:

```json
{
    "person": "gennm.py",
    "car": "gencar.py",  // Зависит от person, поэтому после него
    "person_r": "gennm_r.py"  // Тоже зависит
}
```

---

## ⚙️ Конфигурация config.json

Файл `config.json` определяет, какие модули будут запущены и в каком порядке.

### Формат:
```json
{
    "_comment": "Комментарии игнорируются",
    "ключ_для_имени_файла": "имя_файла_модуля.py",
    "phone": "genph.py",
    "email": "genmail.py"
}
```

### Правила:
1. Ключи с `_` в начале игнорируются (можно использовать для комментариев)
2. Порядок важен для зависимых модулей
3. Каждый модуль должен существовать и содержать функцию `generate(count)`
4. Результаты сохраняются в файлы с именами ключей: `{ключ}.txt`

### Пример полной конфигурации:
```json
{
    "_comment1": "Основные модули",
    "person": "gennm.py",
    
    "_comment2": "Зависимые модули (после person)",
    "person_short": "gensn.py",
    "person_r": "gennm_r.py",
    "person_d": "gennm_d.py",
    "person_v": "gennm_v.py",
    "person_t": "gennm_t.py",
    "person_p": "gennm_p.py",
    
    "_comment3": "Документы и контакты",
    "phone": "genph.py",
    "email": "genmail.py",
    "passport": "genpass.py",
    "snils": "gensnils.py",
    "pers_tin": "gentpers.py",
    
    "_comment4": "Юридические лица",
    "corporation": "gencorpn.py",
    "corp_tin": "gentcorp.py",
    
    "_comment5": "Адреса и даты",
    "adress": "genaddr.py",
    "birthdate": "gendob.py"
}
```

---

## ❗ Устранение проблем

### Общие проблемы

#### 1. Ошибка "ModuleNotFoundError: No module named 'pymorphy3'"
**Причина:** Не установлены зависимости.  
**Решение:**
```bash
pip install pymorphy3 pymorphy3-dicts-ru
```

#### 2. Ошибка "ImportError: No module named 'faker'"
**Решение:**
```bash
pip install faker
```

#### 3. Ошибка "ModuleNotFoundError" для своего модуля
**Причина:** Модуль не существует или опечатка в имени файла.  
**Решение:** Проверьте, что файл существует и имя в `config.json` совпадает.

#### 4. Кракозябры в файлах (Ð˜РІР°РЅРѕРІ)
**Причина:** Проблема с кодировкой.  
**Решение:**
- Убедитесь, что во всех `open()` указано `encoding='utf-8'`
- В Windows консоли выполните `chcp 65001` перед запуском

### Проблемы на Linux

#### 5. Ошибка "Permission denied"
**Решение:**
```bash
chmod +x *.py
chmod 755 data/
```

#### 6. Ошибка "No module named 'venv'"
**Решение:**
```bash
sudo apt install python3-venv  # Debian/Ubuntu
sudo pacman -S python-virtualenv  # Arch
```

#### 7. Ошибка локали
**Решение:**
```bash
sudo apt install locales
sudo locale-gen ru_RU.UTF-8
```

### Проблемы на Windows

#### 8. "Python не найден" или "команда не распознана"
**Решение:**
- Переустановите Python с галочкой "Add Python to PATH"
- Или добавьте Python в PATH вручную

#### 9. Ошибка "Execution Policy" в PowerShell
**Решение:**
```powershell
# Запустите PowerShell от администратора
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### 10. Ошибка при установке pymorphy3 (требуется компилятор)
**Решение:** Установите Visual C++ Build Tools с [официального сайта](https://visualstudio.microsoft.com/visual-cpp-build-tools/)

#### 11. Слишком длинные пути
**Решение (Windows 10/11):**
```powershell
# Включите поддержку длинных путей
# Запустите PowerShell от администратора
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```

---

## 🔬 Разработка и отладка

### Структура модуля для разработчика

Каждый модуль должен:
1. **Содержать функцию `generate(count)`**:
   - Принимает целое число `count`
   - Возвращает список строк длиной `count`

2. **Опционально: поддерживать `set_full_names(names)`** для зависимых модулей

### Пример шаблона модуля:
```python
"""
Модуль для генерации [опишите что генерирует]
"""

# Импорты
import random
import something

# Глобальные переменные для данных (если нужны)
_data_cache = None

def set_some_data(data):
    """Устанавливает данные, от которых зависит модуль"""
    global _data_cache
    _data_cache = data

def generate(count):
    """
    Генерирует count записей.
    
    Алгоритм:
        1. Если нужны внешние данные, проверяем _data_cache
        2. Генерируем count элементов
        3. Возвращаем список
    """
    result = []
    
    # Если модуль независимый
    for _ in range(count):
        # Ваша логика
        item = generate_one()
        result.append(item)
    
    # Если модуль зависимый
    if _data_cache is not None:
        source_data = _data_cache[:count]
        for item in source_data:
            transformed = transform(item)
            result.append(transformed)
    
    # Заполнение, если данных меньше, чем count
    while len(result) < count:
        result.append("Заглушка")
    
    return result

# Вспомогательные функции
def generate_one():
    """Генерирует один элемент"""
    return f"Элемент {random.randint(1, 100)}"

def transform(item):
    """Преобразует входные данные"""
    return f"Преобразовано: {item}"
```

### Отладка нового модуля

Создайте тестовый скрипт `test_module.py`:

```python
# test_gencar.py
import gencar

# Тестируем генерацию
data = gencar.generate(5)
print("Сгенерировано 5 элементов:")
for i, item in enumerate(data, 1):
    print(f"{i}. {item}")

# Проверяем тип и длину
assert isinstance(data, list), "Должен возвращать список"
assert len(data) == 5, "Длина должна быть равна запрошенной"
print("✅ Все тесты пройдены")
```

Запустите:
```bash
python test_gencar.py
```

### Интеграция с основным проектом

После отладки:
1. Поместите файл в основную папку проекта
2. Добавьте запись в `config.json`
3. Запустите `python genfdata.py 10` и проверьте результат в `data/`

---

## 📝 Полезные советы

### Для новичков
- Всегда используйте виртуальное окружение — это изолирует зависимости проекта
- Не забывайте активировать окружение перед работой
- Проверяйте кодировки — везде указывайте `encoding='utf-8'`

### Для продвинутых
- Можно модифицировать существующие модули под свои нужды
- Добавляйте больше вариативности в генераторы
- Используйте реальные данные (списки городов, улиц, фамилий) для большей реалистичности

### Для разработчиков
- Следите за порядком модулей в `config.json` — зависимые должны идти после источников
- Не забывайте про `_full_names_cache` в зависимых модулях
- Обрабатывайте случаи, когда данных меньше, чем `count`

---

## 🎉 Заключение

**genfdata** — это готовое решение для генерации тестовых данных. С его помощью вы можете:

- Наполнять базы данных для тестирования
- Создавать датасеты для машинного обучения
- Тестировать производительность приложений
- Проверять корректность обработки данных в разных форматах

Проект легко расширяется под любые нужды. Добавляйте новые модули, меняйте существующие, адаптируйте под свои задачи.

**Удачи в разработке!** 🚀