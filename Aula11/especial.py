usuario1 = {
    "nome": "João",
    "idade": 25,
    "endereco": {"rua": "Rua Teresa", "bairro": "Centro"}
}

usuario2 = {
    "nome": "Mariana",
    "idade": 30,
    "endereco": {"rua": "Rua Bingen", "bairro": "Bingen"}
}

usuarios = [usuario1, usuario2]

# O .values() pega apenas os valores de cada dicionário, e o zip(*) agrupa por campo
nomes, idades, enderecos = zip(*(u.values() for u in usuarios))

# Convertendo de tupla para lista
nomes = list(nomes)
idades = list(idades)
enderecos = list(enderecos)

print(nomes)
print(idades)
print(enderecos)