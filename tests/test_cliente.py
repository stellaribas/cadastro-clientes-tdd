import sqlite3

from src.cliente import Cliente
from src.database import cadastrar_cliente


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
