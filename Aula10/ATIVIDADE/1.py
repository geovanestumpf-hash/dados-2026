'''
Faça um programa para imprimir:
1
2 2
3 3 3
4 4 4 4
...
n n n n n n n n
Para um n informado pelo usuário. Use uma função que receba um valor n 
inteiro e imprima até a n-ésima linha.
'''

def imprimir(n):
    for i in range(1, n + 1):
        print ([i] * i)

n = int(input("Digite um número: "))
imprimir(n)