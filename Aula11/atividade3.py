#zip - combina duas listas
nomes=['Carlos', 'Adriano', 'Maria']
idades=[11,21,45]
dicionario = dict(zip(nomes,idades))
print(dicionario)

#-----------------------------------
tupla = tuple(zip(nomes,idades))
print(tupla)

#-----------------------------------
lista = list(zip(nomes,idades))
print(lista)
#-------------------------------------
# usuario1 = {
    # 'nome':'Mariana',
    # 'idade':30,
    # 'endereco':{'Rua': 'Rua Bingen', 'Bairro': 'Bingen'}
# }
# usuario2 = {
    # 'nome':'Mariana',
    # 'idade':30,
    # 'endereco':{'Rua': 'Rua Bingen', 'Bairro': 'Bingen'}
# }
# 
#ESTRUTURA PARA UNIR DOIS DICIONARIOS
# lista_plana = [item for par in zip(dicionario.keys(), dicionario.values()) for item in par]