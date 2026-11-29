"""
Módulo responsável pela interface interativa do sistema.

Disponibiliza um menu pelo terminal para realizar operações
de CRUD e validação das entradas fornecidas pelo usuário.
"""

from pathlib import Path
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
    """
    Exibe os dados de um cliente no terminal.

    Args:
        cliente (tuple): Tupla contendo ID, nome,
        e-mail e telefone do cliente.
    """

    id_cliente, nome, email, telefone = cliente

    print(f"ID: {id_cliente}")
    print(f"Nome: {nome}")
    print(f"E-mail: {email}")
    print(f"Telefone: {telefone}")
    print("------------------------------------")


def solicitar_id():
    """
    Solicita e valida o identificador de um cliente.

    Returns:
        int ou None: ID inteiro positivo informado pelo
        usuário ou None caso a entrada seja inválida.
    """

    try:
        id_cliente = int(input("Informe o ID do cliente: "))

        if id_cliente <= 0:
            print("ID inválido.")
            return None

        return id_cliente

    except ValueError:
        print("ID inválido.")
        return None


def solicitar_dados_cliente(atualizacao=False):
    """
    Solicita e valida os dados de um cliente.

    Args:
        atualizacao (bool): Indica se os dados serão
        utilizados para atualizar um cliente existente.
        O valor padrão é False.

    Returns:
        Cliente ou None: Objeto com os dados informados
        ou None caso algum campo obrigatório esteja vazio.
    """

    if atualizacao:
        nome = input("Novo nome: ").strip()
        email = input("Novo e-mail: ").strip()
        telefone = input("Novo telefone: ").strip()

    else:
        nome = input("Nome: ").strip()
        email = input("E-mail: ").strip()
        telefone = input("Telefone: ").strip()

    if not nome or not email or not telefone:
        print("Todos os campos são obrigatórios.")
        return None

    return Cliente(nome, email, telefone)


def cadastrar_cliente_interface(banco):
    """
    Realiza o cadastro de um cliente pela interface.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    print("\n--- Cadastro de cliente ---")

    cliente = solicitar_dados_cliente()

    if cliente is None:
        return

    cadastrar_cliente(cliente, banco)

    print("Cliente cadastrado com sucesso!")


def listar_clientes_interface(banco):
    """
    Exibe os clientes cadastrados pela interface.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    print("\n--- Lista de clientes ---")

    clientes = listar_clientes(banco)

    if not clientes:
        print("Nenhum cliente cadastrado.")

    else:
        for cliente in clientes:
            exibir_cliente(cliente)


def buscar_cliente_interface(banco):
    """
    Realiza a busca de um cliente pela interface.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    print("\n--- Busca de cliente ---")

    id_cliente = solicitar_id()

    if id_cliente is None:
        return

    cliente = buscar_cliente(id_cliente, banco)

    if cliente is None:
        print("Cliente não encontrado.")

    else:
        exibir_cliente(cliente)


def atualizar_cliente_interface(banco):
    """
    Realiza a atualização de um cliente pela interface.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    print("\n--- Atualização de cliente ---")

    id_cliente = solicitar_id()

    if id_cliente is None:
        return

    cliente = buscar_cliente(id_cliente, banco)

    if cliente is None:
        print("Cliente não encontrado.")

    else:
        novos_dados = solicitar_dados_cliente(atualizacao=True)

        if novos_dados is None:
            return

        resultado = atualizar_cliente(
            id_cliente, novos_dados, banco
        )

        if resultado:
            print("Cliente atualizado com sucesso!")

        else:
            print("Cliente não encontrado.")


def excluir_cliente_interface(banco):
    """
    Realiza a exclusão de um cliente pela interface.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    print("\n--- Exclusão de cliente ---")

    id_cliente = solicitar_id()

    if id_cliente is None:
        return

    resultado = excluir_cliente(id_cliente, banco)

    if resultado:
        print("Cliente excluído com sucesso!")

    else:
        print("Cliente não encontrado.")


def executar_sistema(banco):
    """
    Executa a interface interativa do sistema.

    Exibe o menu principal continuamente até que o
    usuário escolha a opção de encerramento.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    while True:
        exibir_menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente_interface(banco)

        elif opcao == "2":
            listar_clientes_interface(banco)

        elif opcao == "3":
            buscar_cliente_interface(banco)

        elif opcao == "4":
            atualizar_cliente_interface(banco)

        elif opcao == "5":
            excluir_cliente_interface(banco)

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    pasta_projeto = Path(__file__).resolve().parent.parent

    pasta_banco = pasta_projeto / "database"

    pasta_banco.mkdir(parents=True, exist_ok=True)

    banco = pasta_banco / "clientes.db"

    executar_sistema(banco)
