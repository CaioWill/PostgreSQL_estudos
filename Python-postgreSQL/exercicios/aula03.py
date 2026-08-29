#transaçoes
import psycopg2

with psycopg2.connect(
    host="localhost", 
    dbname="treino", #nobe do DATABASE
    user="app_user",
    password="senha123",
    port="5432"
) as conexao:

    with conexao.cursor() as cursor:
        try:
            #cursor.execute(
            #    "INSERT INTO contas(nome, valor) VALUES(%s, %s);",
            #    ("willian", 100)
            #)

            cursor.execute(
                "SELECT * FROM contas;"
                )
            resultado = cursor.fetchall()

            for linha in resultado:
                print(linha)
            
            print("\n"*2)
            #cursor.execute(
            #    "UPDATE contas SET valor =  valor - %s WHERE nome = %s;",
            #    (30, "willian")
            #    )

            cursor.execute(
                "UPDATE contas SET valor =  valor + %s WHERE nome = %s;",
                (30, "willian")
                )

            cursor.execute(
                "SELECT * FROM contas;"
                )

            #raise Exception("erro")

            resultados = cursor.fetchall()
            for linha in resultados:
                print(linha)
            print("\n"*2)
            conexao.commit()

        except Exception as erro:

            print(f"Houve um erro na trasação: ERRO {erro}")
            conexao.rollback()

        finally:
            conexao.close()