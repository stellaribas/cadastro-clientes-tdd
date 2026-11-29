"""Módulo responsável pela representação dos clientes do sistema."""


class Cliente:
    """Representa um cliente do sistema."""

    def __init__(self, nome: str, email: str, telefone: str):
        """
        Inicializa um cliente com seus dados pessoais.

        Args:
            nome (str): Nome do cliente.
            email (str): E-mail do cliente.
            telefone (str): Telefone do cliente.
        """

        self.nome = nome
        self.email = email
        self.telefone = telefone
