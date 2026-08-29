# Import e Read de Json
import psycopg2
from psycopg2.extras import Json

with psycopg2.connect(
    host="localhost",
    dbname="treino",
    user="app_user",
    password="senha123",
    port="5432"
) as conexao:

    try:

        with conexao.cursor() as cursor:

            # produto = {
            #     "cor": "azul",
            #     "tamanho": "M",
            #     "tags": ["promocao", "verao"],
            #     "estoque": {"loja_1": 10, "loja_2": 3}
            #     }

            # cursor.execute(
            #     "INSERT INTO produtos_v2(nome, detalhes) VALUES(%s, %s);",
            #     ("carrinho",Json(produto))
            # )

            # cursor.execute(
            #     "SELECT * FROM produtos_v2;"
            #     )
            # resltado = cursor.fetchall()
            # for linha in resltado:
            #     print(linha)

            cursor.execute(
                "UPDATE eventos SET dados = jsonb_set(dados, %s, %s) WHERE id = %s;",
                ('{usuario,nome}', Json("Willian"), 2)
                )

            cursor.execute(
                "SELECT * FROM eventos;"
                )

            resultado = cursor.fetchall()
            for linha in resultado:
                print(linha)

            conexao.commit()
    except Exception as erro:
        conexao.rollback()
        print(f"Houve um erro na execução. ERRO: {erro}")