"""
Módulo responsável pela persistência dos dados dos clientes.

Utiliza SQLite para realizar as operações de cadastro,
listagem, busca, atualização e exclusão de clientes.
"""

import sqlite3
from contextlib import closing

from src.cliente import Cliente


def inicializar_banco(banco):
    """
    Cria a tabela de clientes caso ela ainda não exista.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    with closing(sqlite3.connect(banco)) as conexao:
        with conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT NOT NULL,
                    telefone TEXT NOT NULL
                )
            """)


def cadastrar_cliente(cliente: Cliente, banco):
    """
    Cadastra um cliente no banco de dados.

    Args:
        cliente (Cliente): Cliente que será cadastrado.
        banco: Caminho do arquivo do banco de dados SQLite.
    """

    inicializar_banco(banco)

    with closing(sqlite3.connect(banco)) as conexao:
        with conexao:
            conexao.execute("""
                INSERT INTO clientes (nome, email, telefone)
                VALUES (?, ?, ?)
            """, (cliente.nome, cliente.email, cliente.telefone))


def listar_clientes(banco):
    """
    Retorna todos os clientes cadastrados no banco de dados.

    Args:
        banco: Caminho do arquivo do banco de dados SQLite.

    Returns:
        list: Lista de tuplas contendo os dados dos clientes,
        ordenados pelo ID. Retorna uma lista vazia caso
        não existam clientes cadastrados.
    """

    inicializar_banco(banco)

    with closing(sqlite3.connect(banco)) as conexao:
        clientes = conexao.execute("""
            SELECT id, nome, email, telefone
            FROM clientes
            ORDER BY id
        """).fetchall()

    return clientes


def buscar_cliente(id_cliente: int, banco):
    """
    Busca um cliente pelo seu identificador.

    Args:
        id_cliente (int): Identificador do cliente.
        banco: Caminho do arquivo do banco de dados SQLite.

    Returns:
        tuple ou None: Dados do cliente encontrado ou None
        caso o cliente não exista.
    """

    inicializar_banco(banco)

    with closing(sqlite3.connect(banco)) as conexao:
        cliente = conexao.execute("""
            SELECT id, nome, email, telefone
            FROM clientes
            WHERE id = ?
        """, (id_cliente,)).fetchone()

    return cliente


def atualizar_cliente(id_cliente: int, cliente: Cliente, banco):
    """
    Atualiza os dados de um cliente cadastrado.

    Args:
        id_cliente (int): Identificador do cliente.
        cliente (Cliente): Objeto contendo os novos dados.
        banco: Caminho do arquivo do banco de dados SQLite.

    Returns:
        bool: True se o cliente foi atualizado ou False
        caso nenhum cliente tenha sido encontrado.
    """

    inicializar_banco(banco)

    with closing(sqlite3.connect(banco)) as conexao:
        with conexao:
            cursor = conexao.execute("""
                UPDATE clientes
                SET nome = ?, email = ?, telefone = ?
                WHERE id = ?
            """, (
                cliente.nome,
                cliente.email,
                cliente.telefone,
                id_cliente
            ))

            return cursor.rowcount > 0


def excluir_cliente(id_cliente: int, banco):
    """
    Exclui um cliente pelo seu identificador.

    Args:
        id_cliente (int): Identificador do cliente.
        banco: Caminho do arquivo do banco de dados SQLite.

    Returns:
        bool: True se o cliente foi excluído ou False
        caso nenhum cliente tenha sido encontrado.
    """

    inicializar_banco(banco)

    with closing(sqlite3.connect(banco)) as conexao:
        with conexao:
            cursor = conexao.execute("""
                DELETE FROM clientes
                WHERE id = ?
            """, (id_cliente,))

            return cursor.rowcount > 0
