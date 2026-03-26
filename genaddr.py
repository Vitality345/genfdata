import random
import re
from faker import Faker

def generate(count):
    """Генерирует случайные адреса в различных форматах и странах с локализацией."""
    address_list = []
    
    # Поддерживаемые страны
    countries = ['Россия', 'Великобритания', 'Беларусь', 'Египет', 'Кипр']
    
    # Типы населенных пунктов на русском
    city_types = ['город', 'поселок', 'деревня', 'село']
    
    # Типы районов на русском
    district_types = ['район', 'муниципальный округ']
    
    # Типы улиц на русском для каждой страны
    street_types_ru = {
        'Россия': ['улица', 'проспект', 'переулок', 'бульвар', 'шоссе', 'набережная'],
        'Великобритания': ['улица', 'проспект', 'переулок', 'площадь'],
        'Беларусь': ['улица', 'проспект', 'переулок', 'бульвар'],
        'Египет': ['улица', 'проспект', 'переулок'],
        'Кипр': ['улица', 'проспект', 'переулок', 'площадь']
    }
    
    def clean_russian_name(name):
        """Очищает русские названия от лишних сокращений."""
        # Удаляем сокращения типа "клх", "ст.", "п.", "с.", "д.", "к." в начале
        name = re.sub(r'^(клх|ст\.|п\.|с\.|д\.|к\.)\s*', '', name)
        # Удаляем "респ.", "обл.", "АО" и т.д.
        name = re.sub(r'\s+(респ\.|обл\.|край|АО)$', '', name)
        return name.strip()
    
    def get_street_name(faker_instance, country):
        """Получает название улицы без типа."""
        street = faker_instance.street_name()
        if country in ['Россия', 'Беларусь']:
            # Для русскоязычных стран убираем тип улицы из названия
            street_types = ['ул\.', 'просп\.', 'пер\.', 'бульв\.', 'шоссе', 'наб\.']
            for st_type in street_types:
                street = re.sub(rf'^{st_type}\s+', '', street)
                street = re.sub(rf'\s+{st_type}$', '', street)
        return street.strip()
    
    def get_city_name(faker_instance, country):
        """Получает название города без лишних частей."""
        city = faker_instance.city()
        if country in ['Россия', 'Беларусь']:
            city = clean_russian_name(city)
        return city.strip()
    
    def get_district_name(faker_instance, country):
        """Получает название района."""
        if country == 'Россия':
            district = faker_instance.region() if hasattr(faker_instance, 'region') else ''
            district = clean_russian_name(district)
        elif country == 'Беларусь':
            district = faker_instance.region() if hasattr(faker_instance, 'region') else ''
            district = clean_russian_name(district)
        elif country == 'Великобритания':
            district = faker_instance.county() if hasattr(faker_instance, 'county') else ''
        else:
            district = faker_instance.region() if hasattr(faker_instance, 'region') else ''
        return district.strip()
    
    for _ in range(count):
        # Выбираем случайную страну
        country = random.choice(countries)
        
        # Коды локалей для Faker
        locale_map = {
            'Россия': 'ru_RU',
            'Великобритания': 'en_GB',
            'Беларусь': 'ru_RU',
            'Египет': 'ar_EG',
            'Кипр': 'el_CY'
        }
        
        # Создаем фейкер для выбранной страны
        fake_country = Faker(locale_map[country])
        
        # Генерируем компоненты адреса
        city = get_city_name(fake_country, country)
        district = get_district_name(fake_country, country)
        street = get_street_name(fake_country, country)
        
        # Дополнительные элементы адреса
        house = str(random.randint(1, 200))
        building = str(random.randint(1, 10)) if random.random() > 0.6 else ''
        office = str(random.randint(1, 500)) if random.random() > 0.7 else ''
        floor = str(random.randint(1, 25)) if random.random() > 0.8 else ''
        
        # Выбираем случайный формат адреса
        format_type = random.randint(1, 6)
        
        # Получаем тип улицы на русском для текущей страны
        street_type_ru = random.choice(street_types_ru[country])
        
        if format_type == 1:
            # Полный формат с пояснениями на русском
            address_parts = [country]
            
            # Город
            city_type = random.choice(city_types)
            address_parts.append(f"{city_type} {city}")
            
            # Район (с вероятностью 60%, если есть)
            if district and random.random() > 0.4:
                district_type = random.choice(district_types)
                address_parts.append(f"{district_type} {district}")
            
            # Улица
            address_parts.append(f"{street_type_ru} {street}")
            
            # Дом
            address_parts.append(f"дом {house}")
            
            # Корпус (если есть)
            if building:
                address_parts.append(f"корпус {building}")
            
            # Офис/квартира (если есть)
            if office:
                address_parts.append(f"офис {office}")
            
            # Этаж (если есть)
            if floor:
                address_parts.append(f"этаж {floor}")
            
            formatted = ", ".join(address_parts)
        
        elif format_type == 2:
            # Формат с индексом
            index = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            city_type = random.choice(city_types)
            
            formatted = f"{index}, {country}, {city_type} {city}, {street_type_ru} {street}, дом {house}"
            
            if building:
                formatted += f", корпус {building}"
            if office:
                formatted += f", офис {office}"
        
        elif format_type == 3:
            # Почтовый формат с дефисом
            index = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            city_type = random.choice(city_types)
            
            house_part = house
            if building:
                house_part += f"-{building}"
            
            formatted = f"{country}, {index}, {city_type} {city}, {street_type_ru} {street}, {house_part}"
        
        elif format_type == 4:
            # Краткий формат
            city_type = random.choice(city_types)
            formatted = f"{city_type} {city}, {street_type_ru} {street}, {house}"
        
        elif format_type == 5:
            # Формат с районом
            if district and random.random() > 0.4:
                district_type = random.choice(district_types)
                formatted = f"{city}, {district_type} {district}, {street} {street_type_ru}, дом {house}"
            else:
                formatted = f"{city}, {street} {street_type_ru}, дом {house}"
        
        else:  # format_type == 6
            # Формат с предлогами
            prep_city = random.choice(['в', 'в городе', ''])
            prep_street = random.choice(['на', 'на улице', ''])
            
            parts = [country]
            
            if prep_city:
                parts.append(f"{prep_city} {city}")
            else:
                parts.append(city)
            
            if prep_street:
                parts.append(f"{prep_street} {street}")
            else:
                parts.append(f"{street_type_ru} {street}")
            
            parts.append(f"дом {house}")
            
            if building:
                parts.append(f"корпус {building}")
            
            formatted = ", ".join(parts)
        
        address_list.append(formatted)
    
    return address_list