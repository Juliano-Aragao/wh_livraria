# 📚 Livraria System

Sistema de gerenciamento de acervo de livros e controle de acesso com arquitetura modular, persistência em bancos de dados relacionais MySQL multi-schema e autenticação segura.

---

## 🛠️ Arquitetura do Projeto

```text
livraria_system/
│
├── config/
│   ├── __init__.py
│   └── database.py          # Gerenciamento de conexões MySQL (api_6 e livraria_wh)
│
├── modules/
│   ├── __init__.py
│   ├── auth.py              # Módulo de Autenticação, Cadastro (db_user) e Bcrypt
│   └── catalog.py           # Gestão de acervo, consulta por categoria e cadastro
│
├── uploads/
│   └── capas/               # Armazenamento local das imagens das capas
│
├── tests/
│   ├── __init__.py
│   ├── test_database.py     # Teflake8 --exclude=env,.pytest_cache,__pycache__ --max-line-length=100stes unitários das conexões MySQL
│   └── test_auth.py         # Testes de hash de senha e login
│
├── main.py                  # Interface de linha de comando (CLI) interativa
├── requirements.txt         # Dependências do projeto
├── .gitignore               # Arquivos ignorados pelo Git
└── README.md                # Documentação técnica do projeto

🗄️ Estrutura das Bases de Dados
1. Banco api_6 (Tabela db_user)
SQL
CREATE TABLE db_user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(50) NOT NULL,
    sobrenome VARCHAR(50) NOT NULL,
    idade INT NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL
);

2. Banco livraria_wh (Tabela livro)
SQL
CREATE TABLE livro (
    livro_codigo INT PRIMARY KEY AUTO_INCREMENT,
    livro_nome VARCHAR(150) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    descricao TEXT,
    preco DECIMAL(10,2) NOT NULL,
    capa VARCHAR(255)
);

Como Executar o Projeto
Ativar o Ambiente Virtual:

Bash
source env/bin/activate
Executar a Aplicação:

Bash
python main.py
Executar a Suíte de Testes Automatizados:

Bash
pytest -v
Verificar Aderência PEP 8 (Linter):

Bash
flake8 --exclude=env,.pytest_cache,__pycache__ --max-line-length=100
🔐 Segurança e Boas Práticas
Criptografia de senhas via Bcrypt com salts dinâmicos.

Entrada de senhas mascarada no terminal usando a biblioteca nativa getpass.

Utilização de instruções preparadas (Parameterized Queries) em todas as interações SQL para prevenção contra acoplamentos de SQL Injection.

Verificação dinâmica do sistema de arquivos para validação dos caminhos das capas salvas em uploads/capas/.



rodar o flake8 -> flake8 --exclude=env,.pytest_cache,__pycache__ --max-line-length=100

-- pip install autopep8
autopep8 --in-place --recursive --exclude=env --select=E302,E303 .

-- black- ferramenta mais usada na comunidade Python para formatar arquivos de ponta a ponta.

pip install black
Roda no projeto: black . --exclude="/env/"
roda em arquivo específico: black modulos/utils.py

sudo apt update && sudo apt install tree
tree ->  tree -I "env|venv|__pycache__"