numero = int(input("Digite o número desejado: "))

def contador(n):
    for i in range(n+1):
        for j in range(i):
            print(i, end="")
        print()

contador(numero)