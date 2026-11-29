import pytest
from src.main import exibir_menu, executar_sistema
from src.cliente import Cliente
from src.database import (
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente
)


def test_exibir_menu(capsys):
    exibir_menu()

    saida = capsys.readouterr().out

    assert "SISTEMA DE CADASTRO DE CLIENTES" in saida
    assert "1 - Cadastrar cliente" in saida
    assert "2 - Listar clientes" in saida
    assert "3 - Buscar cliente" in saida
    assert "4 - Atualizar cliente" in saida
    assert "5 - Excluir cliente" in saida
    assert "0 - Sair" in saida


def test_encerrar_sistema(monkeypatch, capsys, tmp_path):
    banco = tmp_path / "teste.db"

    monkeypatch.setattr("builtins.input", lambda mensagem: "0")

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Encerrando o sistema..." in saida


def test_cadastrar_cliente_interface(monkeypatch, capsys, tmp_path):
    banco = tmp_path / "teste.db"

    entradas = iter([
        "1",
        "Ana Souza",
        "ana@email.com",
        "73999999999",
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente cadastrado com sucesso!" in saida

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


def test_listar_clientes_interface(monkeypatch, capsys, tmp_path):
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

    entradas = iter(["2", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "ID: 1" in saida
    assert "Nome: Ana Souza" in saida
    assert "E-mail: ana@email.com" in saida
    assert "Telefone: 73999999999" in saida

    assert "ID: 2" in saida
    assert "Nome: João Silva" in saida
    assert "E-mail: joao@email.com" in saida
    assert "Telefone: 73988888888" in saida


def test_listar_clientes_interface_banco_vazio(monkeypatch, capsys, tmp_path):
    banco = tmp_path / "teste.db"

    entradas = iter(["2", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Nenhum cliente cadastrado." in saida


def test_buscar_cliente_interface(monkeypatch, capsys, tmp_path):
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

    entradas = iter(["3", "2", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "ID: 2" in saida
    assert "Nome: João Silva" in saida
    assert "E-mail: joao@email.com" in saida
    assert "Telefone: 73988888888" in saida

    assert "Nome: Ana Souza" not in saida


def test_buscar_cliente_inexistente_interface(monkeypatch, capsys, tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter(["3", "999", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente não encontrado." in saida
    assert "Nome: Ana Souza" not in saida


def test_atualizar_cliente_interface(monkeypatch, capsys, tmp_path):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter([
        "4",
        "1",
        "Ana Silva",
        "anasilva@email.com",
        "73977777777",
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente atualizado com sucesso!" in saida

    assert buscar_cliente(1, banco) == (
        1, "Ana Silva", "anasilva@email.com", "73977777777"
    )


def test_atualizar_cliente_inexistente_interface(
    monkeypatch, capsys, tmp_path
):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter(["4", "999", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente não encontrado." in saida

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


def test_excluir_cliente_interface(monkeypatch, capsys, tmp_path):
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

    entradas = iter(["5", "2", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente excluído com sucesso!" in saida

    assert buscar_cliente(2, banco) is None

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


def test_excluir_cliente_inexistente_interface(
    monkeypatch, capsys, tmp_path
):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter(["5", "999", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Cliente não encontrado." in saida

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


@pytest.mark.parametrize("opcao", ["9", "abc", ""])
def test_opcao_invalida_menu(
    monkeypatch, capsys, tmp_path, opcao
):
    banco = tmp_path / "teste.db"

    entradas = iter([opcao, "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Opção inválida." in saida
    assert "Encerrando o sistema..." in saida


@pytest.mark.parametrize("opcao", ["3", "4", "5"])
@pytest.mark.parametrize("id_invalido", ["abc", "0", "-1"])
def test_id_invalido_interface(
    monkeypatch, capsys, tmp_path, opcao, id_invalido
):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter([opcao, id_invalido, "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "ID inválido." in saida
    assert "Encerrando o sistema..." in saida

    assert listar_clientes(banco) == [
        (1, "Ana Souza", "ana@email.com", "73999999999")
    ]


@pytest.mark.parametrize("nome,email,telefone", [
    ("", "ana@email.com", "73999999999"),
    ("Ana Souza", "", "73999999999"),
    ("Ana Souza", "ana@email.com", ""),
    ("   ", "ana@email.com", "73999999999")
])
def test_cadastro_campos_vazios(
    monkeypatch, capsys, tmp_path, nome, email, telefone
):
    banco = tmp_path / "teste.db"

    entradas = iter([
        "1",
        nome,
        email,
        telefone,
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Todos os campos são obrigatórios." in saida
    assert "Cliente cadastrado com sucesso!" not in saida
    assert "Encerrando o sistema..." in saida

    assert listar_clientes(banco) == []


@pytest.mark.parametrize("nome,email,telefone", [
    ("", "anasilva@email.com", "73977777777"),
    ("Ana Silva", "", "73977777777"),
    ("Ana Silva", "anasilva@email.com", ""),
    ("   ", "anasilva@email.com", "73977777777")
])
def test_atualizacao_campos_vazios(
    monkeypatch, capsys, tmp_path, nome, email, telefone
):
    banco = tmp_path / "teste.db"

    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    cadastrar_cliente(cliente, banco)

    entradas = iter([
        "4",
        "1",
        nome,
        email,
        telefone,
        "0"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda mensagem: next(entradas)
    )

    executar_sistema(banco)

    saida = capsys.readouterr().out

    assert "Todos os campos são obrigatórios." in saida
    assert "Cliente atualizado com sucesso!" not in saida
    assert "Encerrando o sistema..." in saida

    assert buscar_cliente(1, banco) == (
        1, "Ana Souza", "ana@email.com", "73999999999"
    )
