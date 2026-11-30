'''8) Um motorista deseja colocar no seu tanque X reais de gasolina. 
Escreva um algoritmo para:
1 - ler o preço do litro da gasolina 
2 - ler o valor do pagamento
3 - exibir quantos litros ele conseguiu colocar no tanque.'''

preco_gas = float(input("Quantos reais você deseja abastecer? "))
pagamento = float(input("Insira o quanto você pagou: "))

litros = float(pagamento / preco_gas)

print(f"Você colocou {litros:.3f} litros de gasolina!")