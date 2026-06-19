# 📚 Sistema de Biblioteca (Python + SQLite)

Sistema de gerenciamento de biblioteca desenvolvido em Python com banco de dados SQLite. O projeto permite o controle de usuários, livros e empréstimos, com registro de histórico completo.

---

## 🚀 Funcionalidades

### 👤 Usuários
- Cadastro de usuários
- Listagem de usuários

### 📖 Livros
- Cadastro de livros
- Listagem de livros disponíveis

### 🔄 Empréstimos
- Realizar empréstimo de livros
- Devolver livros
- Verificar se o livro já está emprestado
- Listagem de empréstimos ativos

### 📜 Histórico
- Histórico completo de empréstimos
- Status de cada empréstimo (ativo ou devolvido)

---

## 🧠 Regras do sistema

- Um livro não pode ser emprestado se já estiver com status ativo
- Um usuário deve existir no banco para poder pegar livros
- A devolução é registrada com data e hora
- O histórico não é apagado (somente atualizado com devolução)

---

## 🛠️ Tecnologias utilizadas

- Python 3
- SQLite (sqlite3)
- SQL (queries com JOIN, INSERT, UPDATE, SELECT)
- datetime

---

## 📂 Estrutura do projeto

biblioteca/

- main.py         # Menu principal do sistema
- crud.py         # Lógica de banco de dados (CRUD)
- functions.py    # Funções auxiliares (ex: normalização)
- biblioteca.db   # Banco de dados SQLite

---

## ▶️ Como executar

1. Clone o repositório:
git clone https://github.com/JulioGoerl/biblioteca.git

2. Entre na pasta:
cd biblioteca

3. Execute o sistema:
python main.py

---

## 💡 Exemplo de uso

1- Cadastrar usuário  
2- Cadastrar livro  
3- Listar livros disponíveis  
4- Pegar livro emprestado  
5- Devolver livro  
6- Listar usuários  
7- Listar empréstimos ativos  
8- Listar histórico de empréstimos  
0- Sair  

---

## ⚙️ Detalhes técnicos importantes

- normalização de textos com normalizar()
- uso de strip() e lower()
- JOIN entre tabelas (usuarios, livros, emprestimos)
- controle de empréstimos ativos via data_devolucao IS NULL
- uso de lastrowid
- tratamento de erro com IntegrityError

---

## 🧩 Estrutura do banco de dados

usuarios:
- id
- nome

livros:
- id
- titulo
- autor

emprestimos:
- id
- usuario_id
- livro_id
- data_emprestimo
- data_devolucao

---

## 📌 Objetivo

Praticar:
- Python intermediário
- SQL
- organização de projetos
- lógica de sistemas reais
- JOIN e manipulação de dados
