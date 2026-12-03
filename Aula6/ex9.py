#ESCREVA UM PROGRAMA QUE SOME TODOS OS ELEMENTOS DE UMA LISTA
lista = [10, 40, 20, 30]
soma = 0

for i in lista:
    soma = soma + i
print(f"soma da lista: {soma}")

# INFORME QUAL É O MAIOR VALOR
maior = 0
for i in lista:
    if i > maior:
        maior = i
print(f"O maior número é: {maior}")

#INFORME QUAL É O MENOR VALOR
menor = 9999
for i in lista:
    if i < menor:
        menor = i
print(f"O menor número é: {menor}")