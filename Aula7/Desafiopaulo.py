voto_x = 0
voto_y = 0
voto_b = 0
nulo = 0

while True:
    print("1- Candidato - X\n2- Candidato - Y\n3- Branco\n0- Encerrar Votação")

    voto = input("Digite seu voto: ")

    if voto == "0":
        break
    elif voto == "1":
        voto_x += 1
    elif voto == "2":
        voto_y += 1
    elif voto == "3":
        voto_b += 1
    else:
        nulo +=1

total = (voto_x + voto_y + voto_b + nulo)

print(f"Total de votos: {total}")

print(f"Candidato - x | votos {voto_x} - {voto_x / total * 100:.2f}%")
print(f"Candidato - y | votos {voto_y} - {voto_y / total * 100:.2f}%")
print(f"Branco        | votos {voto_b} - {voto_b / total * 100:.2f}%")
print(f"Nulo          | votos {nulo} -   {nulo / total * 100:.2f}%")