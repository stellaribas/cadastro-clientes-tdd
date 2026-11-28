from src.cliente import Cliente
from src.database import cadastrar_cliente, listar_clientes


def exibir_menu():
    """Exibe o menu principal do sistema."""

    print("\n====================================")
    print("    SISTEMA DE CADASTRO DE CLIENTES")
    print("====================================")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente")
    print("4 - Atualizar cliente")
    print("5 - Excluir cliente")
    print("0 - Sair")


def executar_sistema(banco):
    """Executa a interface interativa do sistema."""

    while True:
        exibir_menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            print("\n--- Cadastro de cliente ---")

            nome = input("Nome: ")
            email = input("E-mail: ")
            telefone = input("Telefone: ")

            cliente = Cliente(nome, email, telefone)

            cadastrar_cliente(cliente, banco)

            print("Cliente cadastrado com sucesso!")

        elif opcao == "2":
            print("\n--- Lista de clientes ---")

            clientes = listar_clientes(banco)

            if not clientes:
                print("Nenhum cliente cadastrado.")

            else:
                for cliente in clientes:
                    print(f"ID: {cliente[0]}")
                    print(f"Nome: {cliente[1]}")
                    print(f"E-mail: {cliente[2]}")
                    print(f"Telefone: {cliente[3]}")
                    print("------------------------------------")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break
