def conversao(horas: int, minutos: int):
    A = "A.M."
    P = "P.M."
    erro = False
    hora = 0
    minuto = 0
    time = ""

    if horas == 0:
        hora = 12
        time = A
    elif horas < 10 and horas > 0:
        hora = "0" + str(horas)
        time = A
    elif horas > 12 and horas <= 24:
        hora = horas - 12
        time = P
    elif horas == 12 and minutos >= 0:
        hora = horas
        time = P
    elif horas < 12:
        hora = horas
        time = A
    elif horas >= 24:
        print("Não é possível converter esse horário!")
        erro = True
    if minutos >= 60:
        print("Não é possível converter esse valor!")
        erro = True
    elif minutos < 10 and minutos > 0:
        minuto = "0" + str(minutos)
    elif minutos == 0:
        minuto = "00"
    else:
        minuto = minutos
    return hora, minuto, time, erro


def exibir(hora, minutos, time):
    print(f"O horário convertido ficou assim: {hora}:{minutos} {time}")


opcao = "N"
while True:
    match opcao:
        case "N":
            try:
                horas = int(input("Digite as horas: "))
                minutos = int(input("Digite os minutos: "))
            except ValueError:
                print("Valor digitado precisa ser um número!")
                continue
            hora, minuto, time, erro = conversao(horas, minutos)
            if erro:
                continue
            exibir(hora, minuto, time)
        case "S":
            break
        case _:
            print("Opção inválida! Tente novamente")
            opcao = input("Deseja sair? ( S / N ) : ").upper()
    opcao = input("Deseja sair? ( S / N ) : ").upper()
print("Fim do programa!")