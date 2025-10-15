def multiples(A: int, B: int, N: int) -> None:
    a, b = A, B
    while b:
        a, b = b, a % b
    gcd = a
    lcm = A * B // gcd

    for multiple in range(lcm, N + 1, lcm):
        print(multiple)

A = int(input())
B = int(input())
N = int(input())

multiples(A, B, N)