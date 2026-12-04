'''
3)Ler uma lista de 10 números e mostre-os na ordem invertida.
'''
lista = []
while len(lista) < 10:
    numero = int(input("Insira 10 números: "))
    lista.append(numero)
print(lista[::-1])