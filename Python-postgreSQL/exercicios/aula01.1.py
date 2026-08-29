import psycopg

with psycopg.connect("host=localhost dbname=treino user=app_user password=senha123 port=5432") as conexao:

    try:
        resultado = conexao.execute(
            "SELECT * FROM produtos "
            "ORDER BY id asc;"
            ).fetchall()

        for linha in resultado:
            print(linha)

        conexao.commit()

    except Exception as erro:
        print(f"houve um erro de execução. ERRO: {erro}")
        conexao.rollback()