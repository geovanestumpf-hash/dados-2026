import random

numero_secreto = random.randint(1,100)
tentativas = 0

print("Tente acertar o número secreto!")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou o número! {numero_secreto} em {tentativas} tentativas!")
        break
    elif palpite < numero_secreto:
        print("Dica: Seu número deve ser maior!")
    else:
        print("Dica: Seu número deve ser menor!")