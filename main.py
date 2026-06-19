from crud import (
    cadastrar_usuario,
    cadastrar_livro,
    emprestar_livro,
    devolver_livro,
    listar_livros_disponiveis,
    listar_usuarios,
    listar_emprestimos_ativos,
    listar_historico
)


def pausar():
    input("\nPressione ENTER para continuar...")


def menu():
    while True:
        print("\n" + "="*40)
        print("SISTEMA DE BIBLIOTECA")
        print("="*40)

        print("Selecione uma ação a ser realizada:\n1- Cadastrar usuário\n"
              "2- Cadastrar livro\n"
              "3- Listar livros disponíveis\n"
              "4- Pegar livro emprestado\n"
              "5- Devolver livro\n"
              "6- Listar usuários\n"
              "7- Listar empréstimos ativos\n"
              "8- Listar histórico de empréstimos\n"
              "0- Sair")
        print("=" * 40)

        try:
            user_input = int(input())
        except ValueError:
            print("Digite um número válido.")
            continue

        if user_input == 1:
            usuario = input("Digite o nome do usuário: ")
            cadastrar_usuario(usuario.lower().strip())
            pausar()
        elif user_input == 2:
            livro = input("Digite o nome do livro: ")
            autor = input("Digite o nome do autor: ")
            cadastrar_livro(livro.strip(), autor.strip())
            pausar()
        elif user_input == 3:
            listar_livros_disponiveis()
            pausar()
        elif user_input == 4:
            nome = input("Nome do usuário: ")
            livro_titulo = input("Título do livro: ")
            emprestar_livro(nome.lower().strip(), livro_titulo.strip())
            pausar()
        elif user_input == 5:
            livro = input("Nome do livro: ")
            devolver_livro(livro.lower().strip())
            pausar()
        elif user_input == 6:
            listar_usuarios()
            pausar()
        elif user_input == 7:
            listar_emprestimos_ativos()
            pausar()
        elif user_input == 8:
            listar_historico()
            pausar()
        elif user_input == 0:
            print("Saindo do sistema")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()