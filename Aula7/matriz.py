matriz = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
print(matriz[0][1]) # Orientação linha/coluna

for linha in matriz:
    print(linha) # Para ver cada elemento
    for elemento in linha:
        print(elemento) # Para ver cada elemento

# Para inserir mais uma linha na matriz
matriz.append([10, 20, 30])
print(matriz)