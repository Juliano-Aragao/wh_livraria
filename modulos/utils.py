import sys
import os
import mysql.connector
import bcrypt  # cria o hash
import getpass  # oculta texto
import pwinput  # exibir os ****  na senha
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.database import conectar_bd
from email_validator import validate_email, EmailNotValidError
from config.database import conectar_bd, DB_USUARIOS_CONFIG, DB_LIVROS_CONFIG

# Importe as configurações junto com a função de conexão
from config.database import conectar_bd, DB_USUARIOS_CONFIG

def cls():
    os.system("cls" if os.name == "nt" else "clear")



def login_old():
    pass
    cls()
    print("=" * 40)
    print("LOGIN AO SISTEMA".center(40))
    print("=" * 40 + "\n")

    cont_tentativas = 0

    while True:
        email = input("E-mail: ").strip()
        senha = pwinput.pwinput("Senha:  ", mask="*").strip()

        # Chama a validação no banco com hash
        if autenticar_usuario(email, senha):
            print("\n🟢 Login realizado com sucesso!")
            input("\nPressione [ENTER] para acessar o painel...")
            return True

        # Trata falhas de e-mail ou senha incorretos
        cont_tentativas += 1
        cls()
        print("=" * 40)
        print("LOGIN AO SISTEMA".center(40))
        print("=" * 40 + "\n")
        print(f"🔴 E-mail ou senha incorretos! Tentativa {cont_tentativas}/3\n")

        if cont_tentativas >= 3:
            print("🔴 Limite de 3 tentativas excedido! Tente novamente mais tarde.")
            input("\nPressione [ENTER] para voltar ao menu...")
            return False


def titulo():
    cls()
    print("=" * 40)
    print("      CADASTRO DE USUÁRIOS".center(40))
    print("=" * 40 + "\n")


def cls():
    os.system("cls" if os.name == "nt" else "clear")


def valida_email():
    cont_email = 0
    while True:
        email = input("Email: ").strip()

        try:
            # Valida e normaliza o e-mail inserido
            emailinfo = validate_email(email, check_deliverability=False)
            email = emailinfo.normalized
            print("🟢 [OK] Email válido!")
            return email  # Retorna o email validado e encerra a função

        except EmailNotValidError:
            cont_email += 1
            print(f"🔴 Email inválido. Tentativa {cont_email}/3.")

            if cont_email >= 3:
                input(
                    "\n[LIMITE EXCEDIDO] Tentativas esgotadas. Pressione [ENTER] para voltar..."
                )
                return None


def cad_user():

    cls()
    titulo()

    # 1. VALIDAÇÃO DO NOME (Apenas letras)
    cont_nome = 0
    while True:
        nome_input = input("Nome: ").strip()
        if nome_input and nome_input.replace(" ", "").isalpha():
            nome = nome_input.title()
            cls()
            break

        cont_nome += 1
        cls()
        titulo()
        print(f" [ERRO] Digite apenas letras para o Nome! {cont_nome}/3")
        if cont_nome >= 3:
            input("\n[LIMITE EXCEDIDO] Voltando ao menu...")
            return None

    # 2. VALIDAÇÃO DO SOBRENOME (Apenas letras)
    cont_sobrenome = 0
    while True:
        sobrenome_input = input("Sobrenome: ").strip()
        if sobrenome_input and sobrenome_input.replace(" ", "").isalpha():
            sobrenome = sobrenome_input.title()
            cls()
            break

        cont_sobrenome += 1
        print(f" [ERRO] Digite apenas letras para o Sobrenome! {cont_sobrenome}/3")
        if cont_sobrenome >= 3:
            input("\n[LIMITE EXCEDIDO] Voltando ao menu...")
            return None

    # 3. VALIDAÇÃO DA IDADE (Maior de 18 anos)
    cont_idade = 0
    while True:
        try:

            idade = int(input("Idade: "))
            if idade >= 18:
                cls()
                break
            else:
                print(
                    f" [ERRO] Idade mínima para se cadastrar é 18 anos.{cont_idade}/3"
                )
        except ValueError:
            print(
                f" [ERRO] Digite apenas números inteiros para a idade. {cont_idade}/3"
            )

        cont_idade += 1
        if cont_idade >= 3:
            input("\n[LIMITE EXCEDIDO] Voltando ao menu...")
            return None

    email = valida_email()
    cls()

    if email is None:
        return None

    # 4. VALIDAÇÃO DA SENHA COM GETPASS (Validação imediata dos 7 dígitos)
    cont_senha = 0
    # 4. VALIDAÇÃO DA SENHA COM PWINPUT
    cont_senha = 0
    while True:
        senha = pwinput.pwinput("Digite uma senha de 7 caracteres: ", mask="*")

        # Validação do tamanho (7 caracteres)
        if len(senha) != 7:
            cls()
            print(
                f" [ERRO] A senha deve ter exatamente 7 caracteres! (Você digitou {len(senha)})\n"
            )
            cont_senha += 1
            if cont_senha >= 3:
                cls()
                input(
                    "\n[LIMITE EXCEDIDO] Tentativas de senha esgotadas. Voltando ao menu..."
                )
                return None
            continue

        # Confirmação da senha
        senha_valida = pwinput.pwinput("Repita a senha para confirmar: ", mask="*")

        if senha == senha_valida:
            cls()
            print("✅ Senha validada com sucesso!")
            print("✅ Cadastro relaizdo com sucesso!")
            input("\nPressione [ENTER] para continuar...")
            break
        else:
            # 💡 só rodam SE AS SENHAS NÃO COINCIDIREM!
            cls()
            print(" [ERRO] As senhas não coincidem. Tente novamente!\n")
            cont_senha += 1
            if cont_senha >= 3:
                input(
                    "\n[LIMITE EXCEDIDO] Tentativas de senha esgotadas. Voltando ao menu..."
                )
                return None

    # GERAÇÃO DO HASH
    salt = bcrypt.gensalt()
    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), salt).decode("utf-8")

    dados = (nome, sobrenome, idade, email, senha_hash)

    salvar_bd_user(dados)

    return dados


def salvar_bd_user(dados_usuario):
    """Insere os dados de um novo usuário na tabela wh_usuarios."""
    if dados_usuario is None:
        print("🔴 Operação cancelada! Nenhum dado válido para salvar.")
        return False

    conexao = None
    cursor = None
    try:
        # Passa as configurações da base de usuários
        conexao = conectar_bd(DB_USUARIOS_CONFIG)
        if conexao is None:
            print("🔴 Não foi possível conectar ao banco de dados.")
            return False

        cursor = conexao.cursor()

        query = """INSERT INTO wh_usuarios (nome, sobrenome, idade, email, senha)
                   VALUES (%s, %s, %s, %s, %s)"""

        # Se dados_usuario for um dicionário:
        if isinstance(dados_usuario, dict):
            valores = (
                dados_usuario["nome"],
                dados_usuario["sobrenome"],
                dados_usuario["idade"],
                dados_usuario["email"],
                dados_usuario["senha"]
            )
        else:
            # Se já for uma tupla/lista
            valores = dados_usuario

        # Executa a query passando a tupla de valores
        cursor.execute(query, valores)
        conexao.commit()

        print("\n✅ Usuário cadastrado com sucesso no banco!")
        return True

    except Exception as err:
        print(f"🔴 Erro ao salvar no banco de dados: {err}")
        return False

    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()


def login():
    cls()
    print("=" * 40)
    print("LOGIN AO SISTEMA".center(40))
    print("=" * 40 + "\n")

    cont_tentativas = 0

    while True:
        # 1. Pede o e-mail usando a validação de formato
        email_digitado = valida_email()
        if email_digitado is None:
            return None

        # 2. Pede a senha com máscara
        senha_digitada = pwinput.pwinput("Senha: ", mask="*").strip()

        # 3. Chama a função que criamos para consultar o MySQL e o Bcrypt
        usuario_logado = validar_acesso_usuario(email_digitado, senha_digitada)

        if usuario_logado:
            print(f"\n🟢 Bem-vindo, {usuario_logado['nome']}! Acesso liberado.")
            input("\nPressione [ENTER] para acessar o painel...")
            return usuario_logado  # Retorna os dados do usuário para o sistema

        # 4. Controle de Tentativas se a validação falhar
        cont_tentativas += 1
        cls()
        print("=" * 40)
        print("LOGIN AO SISTEMA".center(40))
        print("=" * 40 + "\n")
        print(f"🔴 E-mail ou senha incorretos! Tentativa {cont_tentativas}/3\n")

        if cont_tentativas >= 3:
            print("🔴 Limite de 3 tentativas excedido!")
            input("\nPressione [ENTER] para sair...")
            return None


def validar_acesso_usuario(email_digitado, senha_digitada):
    try:
        conexao = conectar_bd(DB_USUARIOS_CONFIG)    # 🟢 Passando o dicionário de configurações

        if not conexao:
            print("🔴 Erro: Não foi possível conectar ao banco de dados.")
            return False

        cursor = conexao.cursor(dictionary=True)
        query = "SELECT * FROM wh_usuarios WHERE email = %s"
        cursor.execute(query, (email_digitado,))
        usuario = cursor.fetchone()

        if not usuario:
            print("🔴 E-mail não encontrado no sistema.")
            return False

        senha_bytes = senha_digitada.encode("utf-8")
        hash_banco = usuario["senha"].encode("utf-8")

        if bcrypt.checkpw(senha_bytes, hash_banco):
            return usuario
        else:
            print("🔴 Senha incorreta.")
            return False

    except Exception as err:
        print(f"🔴 Erro ao validar acesso: {err}")
        return False

    finally:
        if conexao and conexao.is_connected():
            cursor.close()
            conexao.close()


def recuperar_senha():
    cls()
    print("=" * 40)
    print("RECUPERAÇÃO DE SENHA".center(40))
    print("=" * 40 + "\n")

    # 1. Valida o e-mail digitado
    email_digitado = valida_email()
    if email_digitado is None:
        return False

    conexao = None
    try:
        conexao = conectar_bd(DB_USUARIOS_CONFIG)
        if not conexao:
            print("🔴 Erro: Não foi possível conectar ao banco de dados.")
            return False

        cursor = conexao.cursor(dictionary=True)
        query = "SELECT * FROM wh_usuarios WHERE email = %s"
        cursor.execute(query, (email_digitado,))
        usuario = cursor.fetchone()

        if not usuario:
            print("🔴 E-mail não encontrado no sistema.")
            input("\nPressione [ENTER] para voltar...")
            return False

        # 2. Validação de segurança (confirmação pelo Sobrenome cadastrado)
        print(f"\nOlá, {usuario['nome']}! Para redefinir sua senha, confirme seu sobrenome.")
        sobrenome_informado = input("Informe seu sobrenome: ").strip()

        # Compara ignorando maiúsculas/minúsculas e espaços extras
        if sobrenome_informado.lower() != usuario["sobrenome"].strip().lower():
            print("🔴 Dados de validação incorretos!")
            input("\nPressione [ENTER] para voltar...")
            return False

        # 3. Solicita a nova senha e gera o Hash com Bcrypt
        print("\n🟢 Dados confirmados com sucesso!")
        nova_senha = pwinput.pwinput("Digite a nova senha: ", mask="*").strip()
        confirma_senha = pwinput.pwinput("Confirme a nova senha: ", mask="*").strip()

        if nova_senha != confirma_senha:
            print("🔴 As senhas não coincidem!")
            input("\nPressione [ENTER] para voltar...")
            return False

        if len(nova_senha) < 4:
            print("🔴 A senha deve ter no mínimo 4 caracteres!")
            input("\nPressione [ENTER] para voltar...")
            return False

        # Criptografa a nova senha com bcrypt
        salt = bcrypt.gensalt()
        nova_senha_hash = bcrypt.hashpw(nova_senha.encode("utf-8"), salt).decode("utf-8")

        # 4. Atualiza no banco de dados (UPDATE)
        update_query = "UPDATE wh_usuarios SET senha = %s WHERE id = %s"
        cursor.execute(update_query, (nova_senha_hash, usuario["id"]))
        conexao.commit()

        print("\n✅ Senha redefinida com sucesso!")
        input("\nPressione [ENTER] para ir para a tela de login...")
        return True

    except Exception as err:
        print(f"🔴 Erro ao redefinir senha: {err}")
        input("\nPressione [ENTER] para voltar...")
        return False

    finally:
        if conexao and conexao.is_connected():
            cursor.close()
            conexao.close()


def salvar_bd_livro(dados_livro):
    """Insere um novo livro na tabela wh_livros."""
    if not dados_livro:
        print("🔴 Dados do livro inválidos!")
        return False

    conexao = None
    cursor = None
    try:
        # Usa as configurações do banco de livros
        conexao = conectar_bd(DB_LIVROS_CONFIG)
        if not conexao:
            print("🔴 Erro: Não foi possível conectar ao banco de dados de livros.")
            return False

        cursor = conexao.cursor()

        query = """
            INSERT INTO wh_livros (titulo, autor, categoria, preco, quantidade)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, dados_livro)
        conexao.commit()

        print("\n✅ Livro cadastrado com sucesso no banco de dados!")
        input("\nPressione [ENTER] para continuar...")
        return True

    except Exception as err:
        print(f"🔴 Erro ao salvar livro no banco: {err}")
        input("\nPressione [ENTER] para continuar...")
        return False

    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()

def cadastrar_livro():
    cls()
    print("=" * 40)
    print("CADASTRO DE NOVOS LIVROS".center(40))
    print("=" * 40 + "\n")

    titulo = input("Título do livro: ").strip()
    autor = input("Autor: ").strip()
    categoria = input("Categoria/Gênero: ").strip()

    try:
        preco = float(input("Preço (R$): ").replace(",", ".").strip())
        quantidade = int(input("Quantidade em estoque: ").strip())
    except ValueError:
        print("\n🔴 Preço e quantidade devem ser valores numéricos válidos!")
        input("\nPressione [ENTER] para voltar...")
        return False

    dados_livro = (titulo, autor, categoria, preco, quantidade)
    return salvar_bd_livro(dados_livro)


def listar_livros():
    cls()
    print("=" * 80)
    print("CATÁLOGO DE LIVROS CADASTRADOS".center(80))
    print("=" * 80 + "\n")

    conexao = None
    try:
        conexao = conectar_bd(DB_LIVROS_CONFIG)
        if not conexao:
            print("🔴 Erro ao conectar ao banco de dados de livros.")
            input("\nPressione [ENTER] para voltar...")
            return

        cursor = conexao.cursor(dictionary=True)
        query = "SELECT * FROM wh_livros ORDER BY titulo ASC"
        cursor.execute(query)
        livros = cursor.fetchall()

        if not livros:
            print("Nenhum livro cadastrado até o momento.")
        else:
            print(f"{'ID':<4} | {'TÍTULO':<32} | {'CATEGORIA':<15} | {'PREÇO':<10} | {'ESTOQUE'}")
            print("-" * 80)
            for livro in livros:
                print(f"{livro['id']:<4} | {livro['titulo'][:30]:<32} | {livro['categoria'][:13]:<15} | R$ {livro['preco']:<7.2f} | {livro['quantidade']}")

        input("\nPressione [ENTER] para continuar...")

    except Exception as err:
        print(f"🔴 Erro ao buscar livros: {err}")
        input("\nPressione [ENTER] para voltar...")

    finally:
        if conexao and conexao.is_connected():
            cursor.close()
            conexao.close()

def editar_livro():
    cls()
    print("=" * 60)
    print("ALTERAR DADOS DO LIVRO".center(60))
    print("=" * 60 + "\n")

    try:
        id_livro = int(input("Informe o ID do livro que deseja alterar: ").strip())
    except ValueError:
        print("🔴 ID inválido! Digite apenas números inteiros.")
        input("\nPressione [ENTER] para voltar...")
        return False

    conexao = None
    try:
        conexao = conectar_bd(DB_LIVROS_CONFIG)
        if not conexao:
            print("🔴 Erro ao conectar ao banco de dados de livros.")
            input("\nPressione [ENTER] para voltar...")
            return False

        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM wh_livros WHERE id = %s", (id_livro,))
        livro = cursor.fetchone()

        if not livro:
            print("🔴 Livro não encontrado!")
            input("\nPressione [ENTER] para voltar...")
            return False

        print("\n--- DADOS ATUAIS (Deixe em branco e aperte ENTER para manter) ---")
        print(f"1. Título atual: {livro['titulo']}")
        novo_titulo = input("Novo Título: ").strip() or livro['titulo']

        print(f"2. Autor atual: {livro['autor']}")
        novo_autor = input("Novo Autor: ").strip() or livro['autor']

        print(f"3. Categoria atual: {livro['categoria']}")
        nova_categoria = input("Nova Categoria: ").strip() or livro['categoria']

        print(f"4. Preço atual: R$ {livro['preco']:.2f}")
        preco_input = input("Novo Preço (R$): ").strip()
        novo_preco = float(preco_input.replace(",", ".")) if preco_input else livro['preco']

        print(f"5. Quantidade em estoque: {livro['quantidade']}")
        qtd_input = input("Nova Quantidade: ").strip()
        nova_quantidade = int(qtd_input) if qtd_input else livro['quantidade']

        # Executa o UPDATE no MySQL
        update_query = """
            UPDATE wh_livros
            SET titulo = %s, autor = %s, categoria = %s, preco = %s, quantidade = %s
            WHERE id = %s
        """
        cursor.execute(update_query, (novo_titulo, novo_autor, nova_categoria, novo_preco, nova_quantidade, id_livro))
        conexao.commit()

        print("\n✅ Livro atualizado com sucesso!")
        input("\nPressione [ENTER] para continuar...")
        return True

    except ValueError:
        print("\n🔴 Erro: Preço e quantidade devem ser valores numéricos válidos!")
        input("\nPressione [ENTER] para voltar...")
        return False

    except Exception as err:
        print(f"🔴 Erro ao atualizar livro: {err}")
        input("\nPressione [ENTER] para voltar...")
        return False

    finally:
        if conexao and conexao.is_connected():
            cursor.close()
            conexao.close()



#if __name__ ==" __name__":
#cad_user()

# Opção 2: Executa diretamente na mesma linha
# salvar_bd_user(cad_user())
"""
if __name__ == "__main__":
    resultado = valida_email()
    print(f"Resultado final: {resultado}")

"""

#login()
