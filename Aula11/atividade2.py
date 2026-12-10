usuario = {
    'nome':'Mariana',
    'idade':30,
    'endereco':{'Rua': 'Rua Bingen', 'Bairro': 'Bingen'}
}

def apresentar(nome,idade, endereco):
    print(nome)
    print(idade)
    print(endereco['Rua'], endereco['Bairro'])

#apresentar(usuario['nome'], usuario['idade'])
apresentar(**usuario)

numeros=[10,40,60]

def somar(a,b,c):
    print(a+b+c)
somar(*numeros)