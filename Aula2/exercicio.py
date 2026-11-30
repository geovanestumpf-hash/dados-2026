#EXERCICIO DA EMPRESA
horas_normais = float(input("Digite a quantidade de horas normais trabalhadas no ano: "))
horas_extras = float(input("Digite a quantidade de horas extras trabalhadas no ano: "))

#no final do código coloquei :.2f pra ter duas casas decimais na resposta
print(f"Salário anual do funcionário é: R$ {(horas_normais*10)+(horas_extras*15):.2f}")
