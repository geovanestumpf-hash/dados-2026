def conversao(horas, minutos):
    A = "A.M."
    P = "P.M."
    hora = 0
    minuto = 0
    time = ""

    if horas == 0 or horas == 00 or horas == 24:
        hora = 12
        time = P
    elif horas > 12 and horas <= 24:
        hora = horas - 12
        time = P
    elif horas == 12 and minutos >= 0:
        hora = horas
        time = P
    elif horas < 12:
        hora = horas
        time = A
    elif horas > 24:
        print("Não é possível converter esse horário!")
    if minutos > 60:
        print("Não é possível converter valor maior que 60! Tente novamente.")
    elif minutos == 0 or minutos == 00:
        minuto = "00"
    else:
        minuto = minutos
    return hora, minuto, time


def exibir(hora, minutos, time):
    print(f"O horário convertido ficou assim: {hora}:{minutos} {time}")


while True:
    opcao = "N"
    match opcao:
        case "N":
            horas = int(input("Digite as horas: "))
            minutos = int(input("Digite os minutos: "))
            hora, minuto, time = conversao(horas, minutos)
            exibir(hora, minuto, time)
        case "S":
            break
        case _:
            print("Opção inválida! Tente novamente")
            input("Deseja sair? ( S / N ) : ").upper()
    input("Deseja sair? ( S / N ) : ").upper()