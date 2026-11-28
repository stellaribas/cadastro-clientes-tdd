import sqlite3

from src.cliente import Cliente
from src.database import (
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente,
    atualizar_cliente,
    excluir_cliente
)


def test_cadastrar_cliente():
    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    assert cliente.nome == "Ana Souza"
    assert cliente.email == "ana@email.com"
    assert cliente.telefone == "73999999999"


def test_cadastrar_cliente_no_banco(tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    with sqlite3.connect(banco) as conexao:
        resultado = conexao.execute(
            "SELECT id, nome, email, telefone FROM clientes"
        ).fetchone()

    assert resultado is not None
    assert resultado[0] is not None
    assert resultado[1] == "Ana Souza"
    assert resultado[2] == "ana@email.com"
    assert resultado[3] == "73999999999"


def test_listar_clientes(tmp_path):
    banco = tmp_path / "teste.db"

    cliente1 = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cliente2 = Cliente(
        nome="João Silva",
        email="joao@email.com",
        telefone="73988888888"
    )

    cadastrar_cliente(cliente1, banco)
    cadastrar_cliente(cliente2, banco)

    clientes = listar_clientes(banco)

    assert len(clientes) == 2

    assert clientes[0] == (
        1, "Ana Souza", "ana@email.com", "73999999999"
    )

    assert clientes[1] == (
        2, "João Silva", "joao@email.com", "73988888888"
    )


def test_listar_clientes_banco_vazio(tmp_path):
    banco = tmp_path / "teste.db"

    clientes = listar_clientes(banco)

    assert clientes == []


def test_buscar_cliente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente1 = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cliente2 = Cliente(
        nome="João Silva",
        email="joao@email.com",
        telefone="73988888888"
    )

    cadastrar_cliente(cliente1, banco)
    cadastrar_cliente(cliente2, banco)

    resultado = buscar_cliente(2, banco)

    assert resultado == (
        2, "João Silva", "joao@email.com", "73988888888"
    )


def test_buscar_cliente_inexistente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    resultado = buscar_cliente(999, banco)

    assert resultado is None


def test_atualizar_cliente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    novos_dados = Cliente(
        nome="Ana Silva",
        email="anasilva@email.com",
        telefone="73977777777"
    )

    resultado = atualizar_cliente(1, novos_dados, banco)

    assert resultado is True

    assert buscar_cliente(1, banco) == (
        1, "Ana Silva", "anasilva@email.com", "73977777777"
    )


def test_atualizar_cliente_inexistente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    novos_dados = Cliente(
        nome="João Silva",
        email="joao@email.com",
        telefone="73988888888"
    )

    resultado = atualizar_cliente(999, novos_dados, banco)

    assert resultado is False

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


def test_excluir_cliente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente1 = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cliente2 = Cliente(
        nome="João Silva",
        email="joao@email.com",
        telefone="73988888888"
    )

    cadastrar_cliente(cliente1, banco)
    cadastrar_cliente(cliente2, banco)

    resultado = excluir_cliente(1, banco)

    assert resultado is True
    assert buscar_cliente(1, banco) is None

    assert listar_clientes(banco) == [
        (2, "João Silva", "joao@email.com", "73988888888")
    ]


def test_excluir_cliente_inexistente(tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    resultado = excluir_cliente(999, banco)

    assert resultado is False

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]
