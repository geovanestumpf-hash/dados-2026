# Se não tiver 'break' ele roda o código eternamente.
while True:
    numero = int(input("Digite um nº: "))
    if numero == 0:
        print("Zero!")
        break
    print("Nº diferente de zero! Saída do programa digite 0")
print("Fim de programa!")