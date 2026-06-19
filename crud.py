import sqlite3
from datetime import datetime
from functions import normalizar


def conectar():
    return sqlite3.connect("biblioteca.db")


def cadastrar_usuario(usuario):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute('''
        INSERT INTO usuarios (nome) 
        VALUES (?)
        ''', (usuario,))
        conn.commit()
        usuario_id = cursor.lastrowid
        print(f"Usuário cadastrado com sucesso! ID: {usuario_id}")
    except sqlite3.IntegrityError:
        print("Já existe um usuário com esse nome.")

    finally:
        conn.close()


def cadastrar_livro(titulo, autor):
    conn = conectar()
    cursor = conn.cursor()
    titulo = normalizar(titulo)
    cursor.execute('''
    INSERT INTO livros (titulo, autor)
    VALUES (?, ?)
    ''', (titulo, autor.strip()))
    conn.commit()
    conn.close()


def emprestar_livro(nome_usuario, titulo_livro):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('''
    SELECT id FROM usuarios
    WHERE nome = ?
    ''', (nome_usuario,))

    usuario = cursor.fetchone()

    if not usuario:
        print("Usuário não encontrado.")
        conn.close()
        return

    usuario_id = usuario[0]

    titulo_livro = normalizar(titulo_livro)

    cursor.execute("""
        SELECT id FROM livros
        WHERE titulo = ?
    """, (titulo_livro,))

    livro = cursor.fetchone()

    if not livro:
        print("Livro não encontrado.")
        conn.close()
        return

    livro_id = livro[0]

    cursor.execute('''
        SELECT id FROM emprestimos
        WHERE livro_id = ? AND data_devolucao IS NULL
    ''', (livro_id,))

    livro_emprestado = cursor.fetchone()

    if livro_emprestado:
        print("Esse livro já está emprestado.")
        conn.close()
        return

    data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    cursor.execute('''
    INSERT INTO emprestimos (usuario_id, livro_id, data_emprestimo, data_devolucao)
    VALUES (?, ?, ?, NULL)
    ''',(usuario_id, livro_id, data))

    conn.commit()
    conn.close()

    print("Livro emprestado com sucesso.")


def devolver_livro(titulo):
    conn = conectar()
    cursor = conn.cursor()

    titulo = normalizar(titulo)

    cursor.execute("""
            SELECT emprestimos.id, livros.titulo, usuarios.nome
            FROM emprestimos
            JOIN livros ON livros.id = emprestimos.livro_id
            JOIN usuarios ON usuarios.id = emprestimos.usuario_id
            WHERE livros.titulo = ?
            AND emprestimos.data_devolucao IS NULL
        """, (titulo,))

    resultados = cursor.fetchall()

    if not resultados:
        print("Nenhum livro encontrado ou ele não está emprestado.")
        conn.close()
        return

    print("\nEmpréstimos encontrados:")
    for i, emp in enumerate(resultados):
        print(f"{i} - {emp[1].title()} (emprestado para {emp[2].title()})")

    while True:
        try:
            escolha = int(input("\nEscolha qual devolver: "))

            if 0 <= escolha < len(resultados):
                break

            print("Opção inválida.")

        except ValueError:
            print("Digite um número válido.")

    emprestimo_id = resultados[escolha][0]

    data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    cursor.execute("""
        UPDATE emprestimos
        SET data_devolucao = ?
        WHERE id = ?
    """, (data, emprestimo_id,))

    conn.commit()
    conn.close()

    print("Livro devolvido com sucesso!")


def listar_livros_disponiveis():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT livros.id, livros.titulo, livros.autor
        FROM livros
        WHERE livros.id NOT IN (
            SELECT livro_id
            FROM emprestimos
            WHERE data_devolucao IS NULL
        )
    ''')

    livros = cursor.fetchall()

    if not livros:
        print("Nenhum livro disponível.")
    else:
        print("Livros disponíveis:")
        for livro in livros:
            print(f"{livro[0]} - {livro[1].title()} ({livro[2]})")

    conn.close()


def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nome FROM usuarios")
    usuarios = cursor.fetchall()

    print("\nUSUÁRIOS:")
    for u in usuarios:
        print(f"{u[0]} - {u[1].title()}")

    conn.close()


def listar_emprestimos_ativos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT emprestimos.id,
               usuarios.nome,
               livros.titulo,
               emprestimos.data_emprestimo
        FROM emprestimos
        JOIN usuarios ON usuarios.id = emprestimos.usuario_id
        JOIN livros ON livros.id = emprestimos.livro_id
        WHERE emprestimos.data_devolucao IS NULL
    """)

    emprestimos = cursor.fetchall()

    if not emprestimos:
        print("Nenhum empréstimo ativo.")
        conn.close()
        return

    print("\nEMPRÉSTIMOS ATIVOS:")
    for emp in emprestimos:
        print(f"""
ID Empréstimo: {emp[0]}
Usuário: {emp[1].title()}
Livro: {emp[2].title()}
Data: {emp[3]}
-----------------------
""")

    conn.close()


def listar_historico():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT usuarios.nome,
               livros.titulo,
               emprestimos.data_emprestimo,
               emprestimos.data_devolucao
        FROM emprestimos 
        JOIN usuarios ON usuarios.id = emprestimos.usuario_id
        JOIN livros ON livros.id = emprestimos.livro_id
        ORDER BY emprestimos.data_emprestimo DESC
    """)

    historico = cursor.fetchall()

    if not historico:
        print("Nenhum empréstimo registrado.")
        conn.close()
        return

    for usuario, livro, data_emp, data_dev in historico:

        status = "Ativo"

        if data_dev is not None:
            status = f"Devolvido em {data_dev}"

        print(f"Usuário: {usuario.title()}")
        print(f"Livro: {livro.title()}")
        print(f"Emprestado em: {data_emp}")
        print(f"Status: {status}")
        print("-" * 40)

    conn.close()