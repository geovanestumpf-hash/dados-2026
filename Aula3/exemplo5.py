#TERNÁRIO = CONDICIONAL EM LINHA
idade = int(input("Digite a idade:"))
resposta = "Maior de idade" if idade >= 18 else "Menor de idade"
print(resposta)

a = 10
b = 5
maior = a if a > b else b
print(f"Maior número: {maior}")

#TESTE BOOLEANO
if True:
    print("Imprima algo")
    print("teste")

ativo = True
if not ativo:
    print("inativado")
else:
    print("O recurso está ok")