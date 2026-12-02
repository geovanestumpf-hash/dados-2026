frutas = ("morango", "tangerina", "abacaxi", "uva")

# FOR TRADICIONAL
print("EXEMPLO 1 - TRADICIONAL")
for fruta in range(len(frutas)):
    print(fruta, frutas[fruta])

# RECOMENDADO: ENUMERATE
print("\nEXEMPLO 2 - RECOMENDADO")
for indice, fruit in enumerate(frutas):
    print(indice, fruit)