def fib(N):  
    if N <= 1: 
        return N
    
    a = 0
    b = 1 

    for i in range(2, N + 1):  
        c = a + b 
        a = b 
        b = c

    return c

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
