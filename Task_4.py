def make_payment(P: float, current_debt: float = 1000) -> None:
    if P < 0 or (current_debt == 0 and P != 0):
        print('Повторить попытку')
        return

    if current_debt == 0:
        print('Успех')
        return

    if current_debt < 20:
        if P == current_debt:
            print('Успех')
        else:
            print('Повторить попытку')
    else:
        if 20 <= P <= current_debt:
            print('Успех')
        else:
            print('Повторить попытку')

payment = float(input('Введите сумму платежа: '))
make_payment(payment)