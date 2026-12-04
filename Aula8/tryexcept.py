import traceback

try:
    numero = int(input("Digite um número: "))
    print(60/numero) # Caso digite 0 o código é abortado caindo na except:
    print("Continuação de programa...")
except ZeroDivisionError:
    print("Não é possível dividir número por zero!")
except ValueError:
    print("Caracteres inválidos na entrada de dados!")
    traceback.print_exc()
except Exception: # Pega todos os erros e joga num nesse padrão
    print("Ocorreu um erro inesperado!")
print("Fim de programa!")