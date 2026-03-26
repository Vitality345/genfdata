import random

def generate(count):
    """Генерирует корректные 12-значные ИНН для физических лиц.
    Форматы:
    - XXXXXXXXXXXX (без разделителей)
    - XXXX-XXXXXX-XX (с разделителями)
    """
    inn_list = []
    
    # Весовые коэффициенты для 12-значного ИНН
    # Для первого контрольного числа (11-я цифра)
    weights_11 = [7, 2, 4, 10, 3, 5, 9, 4, 6, 8]
    # Для второго контрольного числа (12-я цифра)
    weights_12 = [3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8]
    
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
    formats = ['plain', 'dash']  # plain: XXXXXXXXXXXX, dash: XXXX-XXXXXX-XX
    
    for _ in range(count):
        while True:
            # Генерируем первые 10 цифр ИНН
            # Код налоговой инспекции (4 цифры): первые 2 - код региона, следующие 2 - код подразделения
            region = random.choice(region_codes)
            subdiv = str(random.randint(1, 99)).zfill(2)
            tax_office = region + subdiv
            
            # Порядковый номер налогоплательщика (6 цифр)
            serial = str(random.randint(1, 999999)).zfill(6)
            
            # Первые 10 цифр
            first_10 = tax_office + serial
            
            # Вычисляем первое контрольное число (11-я цифра)
            control_sum_1 = 0
            for i in range(10):
                control_sum_1 += int(first_10[i]) * weights_11[i]
            
            control_1 = control_sum_1 % 11
            if control_1 > 9:
                control_1 = control_1 % 10
            
            # Формируем первые 11 цифр
            first_11 = first_10 + str(control_1)
            
            # Вычисляем второе контрольное число (12-я цифра)
            control_sum_2 = 0
            for i in range(11):
                control_sum_2 += int(first_11[i]) * weights_12[i]
            
            control_2 = control_sum_2 % 11
            if control_2 > 9:
                control_2 = control_2 % 10
            
            # Формируем полный ИНН
            inn = first_11 + str(control_2)
            
            # Убеждаемся, что ИНН не начинается с 0
            if inn[0] != '0':
                # Выбираем случайный формат
                format_type = random.choice(formats)
                
                if format_type == 'plain':
                    # Формат: XXXXXXXXXXXX (без разделителей)
                    formatted = inn
                else:  # format_type == 'dash'
                    # Формат: XXXX-XXXXXX-XX (с разделителями)
                    formatted = f"{inn[:4]}-{inn[4:10]}-{inn[10:]}"
                
                inn_list.append(formatted)
                break
    
    return inn_list