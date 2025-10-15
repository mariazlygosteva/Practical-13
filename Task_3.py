def cost() -> float:
    price = float(input('Введите стоимость покупки: '))
    discount_card = input('Есть ли дисконтная карта? (да/нет): ').lower() == 'да'
    holiday = input('Праздничный день? (да/нет): ').lower() == 'да'

    if price > 30000:
        base_discount = 10
    elif price > 20000:
        base_discount = 7
    elif price > 15000:
        base_discount = 5
    elif price > 5000:
        base_discount = 3
    else:
        base_discount = 0

    total_discount = base_discount
    if discount_card:
        total_discount += 5
    if holiday:
        total_discount += 3

    total_discount = min(total_discount, 15)
    final_price = price * (1 - total_discount / 100)
    return round(final_price, 2)

result = cost()
print(f'Окончательная стоимость: {result}')
