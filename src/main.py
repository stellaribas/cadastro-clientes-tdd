from src.cliente import Cliente
from src.database import (
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente,
    atualizar_cliente,
    excluir_cliente
)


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


def exibir_cliente(cliente):
    """Exibe os dados de um cliente."""

    id_cliente, nome, email, telefone = cliente

    print(f"ID: {id_cliente}")
    print(f"Nome: {nome}")
    print(f"E-mail: {email}")
    print(f"Telefone: {telefone}")
    print("------------------------------------")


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
                    exibir_cliente(cliente)

        elif opcao == "3":
            print("\n--- Busca de cliente ---")

            id_cliente = int(input("Informe o ID do cliente: "))

            cliente = buscar_cliente(id_cliente, banco)

            if cliente is None:
                print("Cliente não encontrado.")

            else:
                exibir_cliente(cliente)

        elif opcao == "4":
            print("\n--- Atualização de cliente ---")

            id_cliente = int(input("Informe o ID do cliente: "))

            cliente = buscar_cliente(id_cliente, banco)

            if cliente is None:
                print("Cliente não encontrado.")

            else:
                nome = input("Novo nome: ")
                email = input("Novo e-mail: ")
                telefone = input("Novo telefone: ")

                novos_dados = Cliente(nome, email, telefone)

                resultado = atualizar_cliente(
                    id_cliente, novos_dados, banco
                )

                if resultado:
                    print("Cliente atualizado com sucesso!")

                else:
                    print("Cliente não encontrado.")

        elif opcao == "5":
            print("\n--- Exclusão de cliente ---")

            id_cliente = int(input("Informe o ID do cliente: "))

            resultado = excluir_cliente(id_cliente, banco)

            if resultado:
                print("Cliente excluído com sucesso!")

            else:
                print("Cliente não encontrado.")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break
