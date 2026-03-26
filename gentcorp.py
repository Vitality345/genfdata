import random

def generate(count):
    """Генерирует корректные 10-значные ИНН для юридических лиц.
    Форматы:
    - XXXXXXXXXX (без разделителей)
    - XXXX-XXXXX-X (с разделителями)
    """
    inn_list = []
    
    # Весовые коэффициенты для 10-значного ИНН
    weights_10 = [2, 4, 10, 3, 5, 9, 4, 6, 8]
    
    # Коды регионов РФ (первые 2 цифры ИНН)
    region_codes = [
        '01', '02', '03', '04', '05', '06', '07', '08', '09', '10',
        '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
        '21', '22', '23', '24', '25', '26', '27', '28', '29', '30',
        '31', '32', '33', '34', '35', '36', '37', '38', '39', '40',
        '41', '42', '43', '44', '45', '46', '47', '48', '49', '50',
        '51', '52', '53', '54', '55', '56', '57', '58', '59', '60',
        '61', '62', '63', '64', '65', '66', '67', '68', '69', '70',
        '71', '72', '73', '74', '75', '76', '77', '78', '79', '80',
        '81', '82', '83', '84', '85', '86', '87', '88', '89', '90',
        '91', '92', '93', '94', '95', '96', '97', '98', '99'
    ]
    
    # Возможные форматы
    formats = ['plain', 'dash']  # plain: XXXXXXXXXX, dash: XXXX-XXXXX-X
    
    for _ in range(count):
        while True:
            # Генерируем первые 9 цифр ИНН
            # Код налоговой инспекции (4 цифры): первые 2 - код региона, следующие 2 - код подразделения
            region = random.choice(region_codes)
            subdiv = str(random.randint(1, 99)).zfill(2)
            tax_office = region + subdiv
            
            # Порядковый номер налогоплательщика (5 цифр)
            serial = str(random.randint(1, 99999)).zfill(5)
            
            # Первые 9 цифр
            first_9 = tax_office + serial
            
            # Вычисляем контрольную сумму
            control_sum = 0
            for i in range(9):
                control_sum += int(first_9[i]) * weights_10[i]
            
            # Вычисляем контрольное число
            control = control_sum % 11
            if control > 9:
                control = control % 10
            
            # Формируем полный ИНН
            inn = first_9 + str(control)
            
            # Убеждаемся, что ИНН не начинается с 0 (уже обеспечено кодом региона)
            if inn[0] != '0':
                # Выбираем случайный формат
                format_type = random.choice(formats)
                
                if format_type == 'plain':
                    # Формат: XXXXXXXXXX (без разделителей)
                    formatted = inn
                else:  # format_type == 'dash'
                    # Формат: XXXX-XXXXX-X (с разделителями)
                    formatted = f"{inn[:4]}-{inn[4:9]}-{inn[9]}"
                
                inn_list.append(formatted)
                break
    
    return inn_list