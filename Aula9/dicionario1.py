# 1 - CONFIGURAÇÃO DE DICIONÁRIO
#====================================

aluno = {
    "nome":"Antonio",
    "idade": 25,
    "curso":"Programação"
}
#print(aluno) # IMPRIME TODO DICIONARIO
#print(aluno["nome"]) # IMPRIME A CHAVE
#print(aluno["idade"], aluno["curso"]) # IMPRIMIR MAIS DE UMA INFO

# 2 - ALTERAR ELEMENTO
#===================================== 
aluno["curso"] = "Programação em Python"
#print(aluno["curso"])

# 3 - ADICIONAR NOVOS ELEMENTOS
#=====================================
aluno["peso"] = 80
aluno["ativo"] = True
#print(aluno)

# 4 - MOSTRA CADA VALOR EM UMA LINHA
#=====================================
#for a in aluno.values():
#    print(f'{a}')

# 5 - 
#======================================
#for nome, curso in aluno.items():
#    print(nome, curso)

# 6 - ADICIONAR NOVOS ELEMENTOS FORMA 2
#======================================
#aluno.update({'bairro':'Centro', 'uf': 'RJ'})

#for nome, bairro in aluno.items():
#    print(nome, bairro)

#print(aluno)

# 7 - SABER AS COLUNAS
#=============================
#for chave in aluno:
#    print(chave)

# 8 - SABER OS VALORES
#=============================
#for valores in aluno.values():
#    print(valores)

#print(aluno.get('nome'))

# 9 - CRIANDO UM DICIONÁRIO VAZIO
#=================================
aluno2 = {}

aluno2["nome"] = input('Digite o nome: ')
aluno2["idade"] = int(input("Digite a idade: "))
aluno2["curso"] = input("Digite o curso: ")
print(aluno2)