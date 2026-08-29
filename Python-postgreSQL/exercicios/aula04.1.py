import psycopg
from psycopg.types.json import Jsonb

with psycopg.connect("host=localhost dbname=treino user=app_user password=senha123 port=5432") as conexao:

    try:

        produto = {
            "cor": "marrom",
            "tamanho": "G",
            "tags": ["promocao", "verao"],
            "estoque": {"loja_1": 4, "loja_2": 2}
            }

        resultado = conexao.execute("SELECT * FROM produtos_v2;")

        for linha in resultado:
            print(linha)

        conexao.execute("INSERT INTO produtos_v2(nome, detalhes) VALUES(%s, %s);", ("Blusa", Jsonb(produto)))

        print("\n"*3)

        resultado = conexao.execute("SELECT * FROM produtos_v2;")

        for linha in resultado:
            print(linha)
        """ jsonb_set(coluna, chave, valor) """
        conexao.execute("UPDATE produtos_v2 SET detalhes = jsonb_set(detalhes, %s, %s) WHERE id = %s", ('{estoque,loja_2}', Jsonb(20), 10))

        resultado = conexao.execute("SELECT * FROM produtos_v2;")

        for linha in resultado:
            print(linha)

        conexao.rollback()

    except Exception as erro:
        print(f"Houve um erro na execução. ERRO: {erro}")
        conexao.rollback()

"""
async e await = vai ver so quando estudar FastAPI
"""