funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
#    print(f)
    print(f[1])

# EXERCÍCIO = MOSTRAR O TOTAL PAGO AOS FUNCIONÁRIOS

# MODO 1
total = sum(f[1] for f in funcionarios)
print(f'Total pago aos funcionários: R$ {total:.2f}')


# MODO 2
salario_total = 0
for f in funcionarios:
    salario_total += f[1]
print(f"Total pago: R$ {salario_total:.2f}")