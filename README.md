# Sistema de Cadastro de Clientes

Projeto acadêmico desenvolvido para a disciplina de Engenharia de Software da Universidade Estadual de Santa Cruz (UESC), com o objetivo de implementar um sistema de cadastro de clientes utilizando a metodologia Test-Driven Development (TDD).

## Funcionalidades

- Cadastro de clientes;
- Listagem de clientes;
- Busca de clientes por ID;
- Atualização de clientes;
- Exclusão de clientes;
- Validação de campos obrigatórios;
- Tratamento de opções e identificadores inválidos;
- Persistência de dados em banco de dados local;
- Interface interativa pelo terminal.

## Tecnologias e ferramentas

- **Python:** linguagem de programação;
- **SQLite:** banco de dados relacional;
- **Pytest:** framework de testes automatizados;
- **Git:** controle de versões;
- **GitHub:** hospedagem do repositório;
- **Pydoc:** geração da documentação do código-fonte;
- **Visual Studio Code:** ambiente de desenvolvimento.

## Metodologia de desenvolvimento

O sistema foi desenvolvido utilizando Test-Driven Development (TDD), seguindo o ciclo:

- **Red:** criação e execução dos testes antes da implementação da funcionalidade, verificando sua falha inicial.
- **Green:** implementação do código necessário para que os testes sejam aprovados.
- **Refactor:** análise e melhoria da estrutura do código, quando necessário, mantendo os testes aprovados.

Foram realizados 13 ciclos de desenvolvimento, resultando em 41 casos de teste automatizados. Também foram realizados testes manuais para verificar o funcionamento das funcionalidades e a persistência dos dados.

## Estrutura do projeto

- `database/`: diretório destinado ao banco de dados local.
- `docs/`: documentação HTML gerada pelo Pydoc.
- `src/`: código-fonte do sistema.
- `tests/`: testes automatizados.
- `pytest.ini`: configurações do Pytest.
- `requirements.txt`: dependências do projeto.
- `.gitignore`: definição dos arquivos ignorados pelo Git.

## Pré-requisitos

- Python 3;
- Git;
- Pip;
- Suporte à criação de ambientes virtuais Python.

O projeto foi desenvolvido e testado utilizando Python 3.13.7 e Pytest 9.2.0.

## Instalação e configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/stellaribas/cadastro-clientes-tdd.git
cd cadastro-clientes-tdd
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

## Execução do sistema

Na pasta raiz do projeto, com o ambiente virtual ativado, execute:

```bash
python -m src.main
```

O sistema será executado pelo terminal. O banco de dados `clientes.db` será criado automaticamente no diretório `database/` na primeira operação que acessar o banco, mantendo os dados armazenados após o encerramento da aplicação.

## Execução dos testes automatizados

```bash
python -m pytest -v
```

Resultado esperado: 41 testes aprovados (`41 passed`).

Os testes que utilizam o banco de dados são executados com arquivos temporários, por meio da fixture `tmp_path` do Pytest, garantindo o isolamento em relação ao banco de dados utilizado pelo sistema.

## Documentação do código-fonte

O código-fonte foi documentado utilizando docstrings, com descrições dos módulos, classes, funções, parâmetros e retornos, quando aplicável. A documentação foi gerada utilizando a ferramenta Pydoc.

### Visualização pelo navegador

A documentação HTML está disponível no diretório `docs/`:

- [Módulo cliente](docs/src.cliente.html)
- [Módulo database](docs/src.database.html)
- [Módulo main](docs/src.main.html)

Após clonar o repositório, abra os arquivos HTML em um navegador para visualizar a documentação formatada.

### Visualização pelo terminal

```bash
python -m pydoc src.cliente
python -m pydoc src.database
python -m pydoc src.main
```

### Geração da documentação

Para gerar novamente a documentação HTML, execute:

```bash
python -m pydoc -w src.cliente src.database src.main
```

Em seguida, mova os arquivos HTML gerados para o diretório `docs/`, substituindo os arquivos anteriores.

## Autoria

- **Discente:** Stella da Silva Ribas
- **Curso:** Ciência da Computação
- **Disciplina:** Engenharia de Software
- **Instituição:** Universidade Estadual de Santa Cruz (UESC)
- **Ano:** 2026