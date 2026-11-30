#TESTE LÓGIGO MAIS CONDIÇÕES
nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
media = (nota1 + nota2)/2
print(f"Média: {media:.1f}")

#Importante começar pelo maior nesse caso, o programa para onde
##encontra primeira condição escrita 
if media >=9:
    print("Aprovado com Louvor!")
elif media >=7:
    print("Aprovado!")
elif media >=5:
    print("Recuperação!")
else:
    print("Reprovado!")
