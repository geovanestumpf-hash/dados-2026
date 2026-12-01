idade = int(input("Digite sua idade: "))
possui_habilitacao = True

#TESTE TERNÁRIO
print("Pode dirigir!" if idade >= 18 and possui_habilitacao else "Não pode dirigir!")
