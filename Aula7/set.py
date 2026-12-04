numeros = [10,4,9,10,5,4,30,20]

# set = cria uma lista desordenada com elementos unicos
nums = list(set(numeros))  
print(nums)

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Marrom", "Cinza", "Laranja"]
cores3 = cores2

# id = retorna o endereço de memória de um objeto
print(id(cores))
print(id(cores2))
print(id(cores3))

# sorted = altera a ordem em uma nova lista 
cores.sort()
print(cores)
print(sorted(cores))
print(cores)
