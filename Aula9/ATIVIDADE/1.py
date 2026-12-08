'''
1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:
'''
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

# 1 - Quantidade de Elementos;
print(f"Quantidade de elementos: {len(numeros)}")

# 2 - Maior Numero
print(f"O maior número é: {max(numeros)}")

# 3 - Menor Numero
print(f"O menor número é: {min(numeros)}")

# 4 - Soma
soma = sum(numeros)
print(f"A soma dos números é: {soma}")

# 5 - Média
print(f"A média dos números é: {soma/len(numeros)}")

# 6 - Quantidade de pares
qtd_pares = [n for n in numeros if n % 2 == 0]
print(f"A quantidade de pares é: {qtd_pares}")

# 7 - Quantidade de impares
qtd_impar = [n for n in numeros if n % 2 != 0]
print(f"A quantidade de pares é: {qtd_impar}")

# 8 - Numeros maiores que 20
maior_20 = [n for n in numeros if n > 20]
print(maior_20)

# 9 - NUmeros menores que 20 
menor_20 = [n for n in numeros if n < 20]
print(menor_20)