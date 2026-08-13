from math import sqrt

 
def p(N):
    primos = []

    for numero in range(2, N+1):
        eh_primo = True

        for divisor in range(2, int(sqrt(numero)) + 1):
            if numero % divisor == 0:
                eh_primo = False
                break

        if eh_primo:
            primos.append(numero)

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