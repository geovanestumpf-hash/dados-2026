#Leia a idade de uma pessoa e informe: 
#Menor de 12 anos - Criança
#de 12-17 anos - Adolescente
#18 anos ou mais - Adulto

idade = int(input("Digite sua idade: "))

if idade < 12:
    print("Criança")
elif idade > 12 and idade < 17:
    print("Adolescente")
else:
    print("Adulto")
   