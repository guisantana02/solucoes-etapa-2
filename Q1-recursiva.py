def fib(N):
    if N <= 1:
        return N

    return fib(N - 1) + fib(N - 2)

while True:
    while True:
        try:
            N = int(input("Digite um número inteiro maior ou igual a 0: "))
            if N >= 0:
                break
            print("Entrada inválida!")

        except ValueError:
            print("Entrada inválida!")

    print(f"fib({N})={fib(N)}")

    continuar = input("Deseja testar outra entrada? (s/n): ")
    if continuar.lower() != "s":
        break