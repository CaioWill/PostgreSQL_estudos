# Codigo repetido em funções
import psycopg
from psycopg.types.json import Jsonb


class Metadados_livro:
    def __init__(self, tema, editora, idioma, tags):
        self.categoria = tema
        self.editora = editora
        self.idioma = idioma
        self.tags = tags


def metadados():
    print("Metadados do livro:")
    tema = str(input("Tema: "))
    editora = str(input("Editora: "))
    idioma = str(input("Idioma: "))
    tags = str(input("Tags: "))
    a1 = Metadados_livro(tema, editora, idioma, tags)
    return a1.__dict__

def nome_autor():
    autor = str(input("Nome do Autor: "))
    resultado = conexao.execute("SELECT id FROM autores WHERE nome %% %s::TEXT ;", (autor, )).fetchall()
    return resultado[0][0]

def nome_membro():
    membro = str(input("Nome do membro: "))
    resultado = conexao.execute("SELECT id FROM membros WHERE nome %% %s;", (membro, )).fetchall()
    return resultado[0][0]

def nome_livro():
    livro = str(input("Titulo do livro: "))
    resultado = conexao.execute("SELECT id FROM livros WHERE titulo %% %s::TEXT ;", (livro, )).fetchall()
    return resultado[0][0]

with psycopg.connect("host=localhost dbname=biblioteca user=app_user password=senha123 port=5432") as conexao:

    text = [
        "1. Cadastrar um novo livro",
        "2. Cadastrar um novo membro.",
        "3. Realizar um empréstimo ",
        "4. Marcar um empréstimo como devolvido.",
        "5. Listar todos os empréstimos ativos",
        "6. Buscar um livro por título.",
        ]
    print("\n".join(text))

    opcao = int(input("Selecione uma opção: "))
    if opcao == 1:
        try:
            titulo = str(input("Titulo do livro: "))
            publicacao = str(input("Data de publicação: "))
            preco = float(input("Preço do livro: "))
            estoque = int(input("Quantidade em estoque: "))
            id_autor = nome_autor()
            dados = metadados()

            conexao.execute("INSERT INTO livros(titulo, publicação, preço, Estoque, autor_id, metadados) VALUES(%s::TEXT, %s::DATE, %s::NUMERIC(4,2), %s::NUMERIC, %s::INTEGER, %s::JSONB);",
            (titulo, publicacao, preco, estoque, id_autor, Jsonb(dados)))


            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    elif opcao == 2:
        try:
            nome = str(input("Nome do novo Membro: "))
            email = str(input("Email: "))
            telefone = str(input("Telefone: "))

            conexao.execute("INSERT INTO membros(nome, email, telefone) VALUES(%s::TEXT, %s::TEXT, %s::TEXT);",
            (nome, email, telefone))

            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    elif opcao == 3:
        try:
            id_livro = nome_livro()
            id_membro = nome_membro()
            devolucao = str(input("Data de devolução: "))
            

            conexao.execute("INSERT INTO emprestimos(livro_id, membro_id, data_devolução) VALUES(%s::INTEGER, %s::INTEGER, %s::DATE);",
            (id_livro, id_membro, devolucao))

            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    elif opcao == 4:
        try:
            id_membro = nome_membro()
            id_livro = nome_livro()

            conexao.execute("UPDATE emprestimos SET status = 'devolvido', data_devolução = NOW() WHERE membro_id = %s::INTEGER AND livro_id = %s::INTEGER;", (id_membro, id_livro))

            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    elif opcao == 5:
        try:
            resultado = conexao.execute("SELECT * FROM emprestimos_ativos")
            for linha in resultado:
                texto = [
                    "-"*10,
                    f"Membro: {linha[0]}",
                    f"Livro: {linha[1]}",
                    f"Estatos: {linha[2]}",
                    f"Data de devolucao: {linha[3]}",
                    "-"*10
                    ]
                print("\n".join(texto))
            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    elif opcao == 6:
        try:
            titulo = str(input("Titulo do livro: "))

            resultado = conexao.execute("SELECT * FROM livros WHERE titulo %% %s;", (titulo, )).fetchall()

            for linha in resultado:
                print(linha)

                        
            conexao.commit()
        except Exception as erro:
            print(f"Houve um erro. ERRO: {erro}")
            conexao.rollback()

    else:
        autor = str(input('testes: '))
        resultado = conexao.execute("SELECT id FROM autores WHERE nome %% %s::TEXT ;", (autor, )).fetchall()

        id_autor = resultado[0][0]

        print(id_autor)