from modulos.utils import (
    cls,
    cad_user,
    login,
    recuperar_senha,
    listar_livros,
    cadastrar_livro,
    editar_livro,
)


def menu_livros(usuario):
    """Segundo menu: Painel de Gerenciamento do Catálogo de Livros."""
    while True:
        cls()
        print("=" * 50)
        print(f"PAINEL DO SISTEMA - Usuário: {usuario['nome']}".center(50))
        print("=" * 50 + "\n")
        print("1 - Listar Livros")
        print("2 - Cadastrar Livro")
        print("3 - Alterar Dados do Livro")
        print("4 - Sair do Painel (Logoff)\n")

        try:
            opcao = int(input("Opção: ").strip())

            if opcao == 1:
                listar_livros()

            elif opcao == 2:
                cadastrar_livro()

            elif opcao == 3:
                editar_livro()

            elif opcao == 4:
                print(f"\nAté logo, {usuario['nome']}! Saindo do painel...")
                break

            else:
                cls()
                print("\n🔴 Opção inválida! Digite um número de 1 a 4.")
                input("\nPressione [ENTER] para tentar novamente...")

        except ValueError:
            cls()
            print("\n🔴 Entrada inválida! Digite apenas números inteiros.")
            input("\nPressione [ENTER] para tentar novamente...")


def menu_interativo():
    """Primeiro menu: Acesso ao Sistema e Autenticação."""
    while True:
        cls()
        print("=" * 40)
        print("Acesso ao Sistema - Livros WH".center(40))
        print("=" * 40 + "\n")
        print("1 - Acessar o Sistema")
        print("2 - Fazer Cadastro")
        print("3 - Recuperar Senha")
        print("4 - Sair\n")

        try:
            acesso = int(input("Opção: ").strip())

            if acesso == 1:
                print("\n[INFO] Acessando o sistema...")
                usuario_logado = login()

                # Se o login retornar o dicionário do usuário, entra no segundo menu
                if usuario_logado:
                    menu_livros(usuario_logado)

            elif acesso == 2:
                print("\n[INFO] Iniciando cadastro...")
                cad_user()

            elif acesso == 3:
                print("\n[INFO] Recuperando senha...")
                recuperar_senha()

            elif acesso == 4:
                print("\nSaindo do sistema. Até logo!")
                break

            else:
                cls()
                print("\n🔴 Opção inválida! Digite uma opção entre 1 e 4.")
                input("\nPressione [ENTER] para tentar novamente...")

        except ValueError:
            cls()
            print("\n🔴 Entrada inválida! Digite apenas números inteiros.")
            input("\nPressione [ENTER] para tentar novamente...")


if __name__ == "__main__":
    menu_interativo()