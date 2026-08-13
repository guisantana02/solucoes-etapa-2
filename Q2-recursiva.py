from math import sqrt


def p(N):
    if N == 2:
        return [2]

    primos = p(N-1)
    eh_primo = True

    for divisor in primos:
        if divisor > sqrt(N):
            break

        if N % divisor == 0:
            eh_primo = False
            break

    if eh_primo:
        primos.append(N)

    return primos

while True:
    try:
        N = int(input("Digite um número inteiro maior que 1: "))
        if N > 1:
            break
        print("Entrada inválida!")

    except ValueError:
        print("Entrada inválida!")

print(f"p({N}) = {p(N)}")