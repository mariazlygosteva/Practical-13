def card() -> float:
    bonuses = {5: 0, 10: 0, 25: 3, 50: 8, 100: 20}

    while True:
        value = float(input('Введите стоимость карты ($): '))
        if value in bonuses:
            return value + bonuses[value]
        print('Ошибка: допустимые значения: $5, $10, $25, $50, $100')

result = card()
print(f'Общая стоимость карты с учетом бонуса: ${result}')