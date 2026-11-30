#TESTE LÓGIGO MAIS CONDIÇÕES
#REGRAS:
#1 - Nota acima de 9 = Aprovado com Louvor!
#2 - Nota de 7 a 8.9 = Aprovado!
#3 - Nota de 5 a 6.9 = Recuperação!
#4 - Nota abaixo de 5 = Reprovado!
nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
media = (nota1 + nota2)/2
print(f"Média: {media:.2f}")

match media:
    case _ if media >= 9:
        print("Aprovado com Louvor!")
    case _ if media >= 7 and media < 9:
        print("Aprovado!")
    case _ if media >= 5 and media < 7:
        print("Recuperação!")
    case _ if media < 5:
        print("Reprovado!")