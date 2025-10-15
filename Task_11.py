def simple(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def main() -> None:
    try:
        N = int(input('Введите N: '))
        if N < 1:
            print('Ошибка: N должно быть ≥ 1')
            return

        print(f'Простые числа до {N}:')
        print(*[num for num in range(2, N + 1) if simple(num)])

    except ValueError:
        print('Ошибка: введите целое число')


if __name__ == "__main__":
    main()