'''7) A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. 
Cada pãozinho custa R$ 0,50 e 
a broa custa R$ 5,00. 
Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos)
Quanto deve guardar numa conta de poupança (10% do total arrecadado). 
Você foi contratado para fazer os cálculos para o dono. 
Com base nestes fatos, faça um algoritmo para:
1 - Ler as quantidades de pães e de broas
2 - Calcular os dados solicitados.'''

valor_pao = 0.50
valor_broa = 5.00

qtd_vda_pao = int(input("Insira a quantidade de pães vendidos: "))
qtd_vda_broa = int(input("Insira a quantidade de broas vendidas: "))

calculo = float(qtd_vda_broa * valor_broa + qtd_vda_pao * valor_pao)

print(f"Você arrecadou R$ {calculo:.2f}!".replace(".",","))
print(f"Você deve guardar R$ {calculo*0.1:.2f} na conta poupança!".replace(".",","))