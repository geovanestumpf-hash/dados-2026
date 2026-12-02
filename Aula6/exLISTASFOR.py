nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

'''
SEMPRE QUE FOR PROCURAR EM LISTA TEM QUE 
USAR UMA ESTRUTURA DE REPETIÇÃO
'''

for nome in nomes:
    if procurar == nome:
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")