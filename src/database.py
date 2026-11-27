import sqlite3

from src.cliente import Cliente


def cadastrar_cliente(cliente: Cliente, banco):
    """Cadastra um cliente no banco de dados."""

    conexao = sqlite3.connect(banco)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            telefone TEXT NOT NULL
        )
    """)

    conexao.execute("""
        INSERT INTO clientes (nome, email, telefone)
        VALUES (?, ?, ?)
    """, (cliente.nome, cliente.email, cliente.telefone))

    conexao.commit()
    conexao.close()