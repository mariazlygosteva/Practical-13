def digits_increasing(A: int, B: int) -> None:
    A, B = sorted([A, B])
    digits = {'1', '3', '4', '8', '9'}

    for num in range(A, B + 1):
        if all(d in digits for d in str(num)):
            print(num)

A, B = map(int, input().split())
digits_increasing(A, B)