def fibonacci() -> None:
    n = int(input())

    if n <= 0:
        print('')
        return
    elif n == 1:
        print('1')
        return

    f = [1, 1]

    for i in range(2, n):
        f.append(f[-1] + f[-2])

    print(' '.join(map(str, f)))

fibonacci()