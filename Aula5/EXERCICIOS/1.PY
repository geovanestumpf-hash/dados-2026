'''
1)Pedir o usuário para digitar um número e mostrar a tabuada desse número
'''

print("CALCULADORA DE TABUADA")
numero = int(input("Digite um número: "))

for tabuada in range(1,11):
    print(f"{numero} X {tabuada} = {numero*tabuada}")