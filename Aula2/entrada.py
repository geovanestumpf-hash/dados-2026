nome = input("Digite o seu nome:")
idade = int(input("Digite a sua idade:"))
altura = float(input("Digite a sua altura:"))

print (f"{nome} tem {idade} anos de idade") #format = formatação variavel e texto
print (type(nome), type(idade))
# %s = string; %d = decimal (inteiro); %.2f = float
print ("O nome do aluno é %s, ele tem a idade %d e a altura de %.2f" %(nome, idade, altura))