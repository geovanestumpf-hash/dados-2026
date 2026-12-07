pessoa = ("João", 23, "Solteiro", ("Programador", "Java"))
print(type(pessoa))
print(len(pessoa))
print(pessoa[0], pessoa[1], pessoa[2], pessoa[3][1])
# tudo que fica na no segundo parenteses é uma tupla dentro de outra, por isso o último
# código tem dois números

print(id(pessoa))
pessoa_antiga = pessoa
pessoa = pessoa + ('joao@gmail.com',)
print(id(pessoa))
print(pessoa_antiga)
print(pessoa)