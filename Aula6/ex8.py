# PROCURAR SE O PAÍS DIGITADO ESTÁ NA LISTA
paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do país procurado: ")

for p in paises: 
    if pais.lower() == p.lower():
        print ("Pais encontrado")
        break
else: 
    print("Pais não encontrado")