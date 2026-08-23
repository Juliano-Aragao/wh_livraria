import mysql.connector
from mysql.connector import Error

DB_LIVROS_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "***************",
    "database": "Wh_livros",
}

DB_USUARIOS_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "***************",
    "database": "Wh_livros_usuarios",
}


def conectar_bd(config):
    try:
        # Passamos as configurações do dicionário diretamente usando desempacotamento (**config)
        conexao = mysql.connector.connect(**config, autocommit=True)
        if conexao.is_connected():
            return conexao
    except Error as err:
        print(f"🔴 Erro ao conectar ao MySQL: {err}")
        return None


def testar_conexoes():
    """Função exclusiva para testar e exibir o status no terminal."""
    print("=" * 50)
    print("      TESTANDO CONEXÕES COM OS BANCOS DE DADOS     ")
    print("=" * 50)

    # Teste Livros
    try:
        conn_liv = mysql.connector.connect(**DB_LIVROS_CONFIG)
        if conn_liv.is_connected():
            print("🟢 [OK] Conexão com o banco 'Wh_livros' estabelecida!")
            conn_liv.close()
    except Error as e:
        print(f"🔴 [FALHA] Não foi possível conectar em 'Wh_livros': {e}")

    # Teste Usuários
    try:
        conn_usr = mysql.connector.connect(**DB_USUARIOS_CONFIG)
        if conn_usr.is_connected():
            print("🟢 [OK] Conexão com o banco 'Wh_livros_usuarios' estabelecida!")
            conn_usr.close()
    except Error as e:
        print(f"🔴 [FALHA] Não foi possível conectar em 'Wh_livros_usuarios': {e}")

    print("=" * 50)


if __name__ == "__main__":
    testar_conexoes()
