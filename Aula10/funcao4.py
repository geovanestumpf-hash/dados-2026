# funçoes com mais de um retorno
def operacoes(a,b):
    return a+b, a-b, a*b, a/b

soma, sub, multi, div = operacoes(10,2)
print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multiplicacao: {multi}")
print(f"Divisão: {div}")

def operacoes(a,b):
    return [a+b, a-b, a*b, a/b]


# FAZENDO USANDO A POSIÇÃO NA LISTA
def operacoes(a,b):
    return [a+b, a-b, a*b, a/b]

div = operacoes(10,2)
print(f"Divisão:{div[3]}")