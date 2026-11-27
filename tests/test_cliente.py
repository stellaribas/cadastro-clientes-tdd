from src.cliente import Cliente

def test_cadastrar_cliente():
    cliente = Cliente(
        nome="Ana Souza",
        email="ana@email.com",
        telefone="73999999999"
    )

    assert cliente.nome == "Ana Souza"
    assert cliente.email == "ana@email.com"
    assert cliente.telefone == "73999999999"