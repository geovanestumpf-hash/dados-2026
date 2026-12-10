def cadastrar_usuario():
    print("Usuário cadastrado!")

def listar_usuarios():
    print("Listar usuários!")

def sair():
    print("Encerrando o sistema!")

def main():
    while True:
        print("\n===Menu===")
        print("1-Cadastrar Usuários")
        print("2-Listar Usuários")
        print("3-Sair")

        opcao = int(input("Escolha uma opcao: "))

        if opcao == 1:
            cadastrar_usuario()
        elif opcao == 2:
            listar_usuarios()
        elif opcao == 3:
            sair()
            break
        else:
            print("Opção Inválida")

if __name__ == "__main__":
    main()