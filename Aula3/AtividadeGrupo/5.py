nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
condicao = input("Digite sua condição (Deficiente, Gestante, Nenhum): ")

if idade >65 or condicao=="Deficiente" or condicao=="Gestante":
    print("Fila preferencial")
else:
    print("Fila comum")