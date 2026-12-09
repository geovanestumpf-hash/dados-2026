def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_quant_venda, comissao_percentual

vendas=[200,500,1000,2000,5000,3000]
print(calcular_comissao(vendas))

# SAIR O TEXTO SEPARADO COMISSAO QTD + COMISSAO PERCENTUAL
# MODELO POR INDICE
print(f"Valor QTD: R$ {calcular_comissao(vendas)[0]:.2f}")
print(f"Valor Percentual: R$ {calcular_comissao(vendas)[1]:.2f}")

# MODELO POR VARIAVEL 
comissao1, comissao2 = calcular_comissao(vendas)
print(f"Comissao por quantidade: R$ {comissao1:.2f}")
print("Comissao por percentual:", comissao2)