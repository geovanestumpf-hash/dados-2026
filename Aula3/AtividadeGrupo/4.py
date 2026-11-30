'''4) Escreva um programa que funcione como uma calculadora simples de 
soma (+), subtração(-), multiplicação(*) e divisão(/)
Exemplo:
Entrada: 10 * 2
Saída esperada: 10 * 2 = 20'''

num1 = float(input("Digite o primeiro número: "))
operador = input("Digite um dos operadores a seguir (+ ; - ; * ; /): ")
num2 = float(input("Digite o segundo número: "))
calculo = {
    '+': num1 + num2,
    '-': num1 - num2,
    '*': num1 * num2,
    '/': num1 / num2 if num2 != 0 else "Erro divisão por zero!"
}

print(f"{calculo[operador]:.5f}")
