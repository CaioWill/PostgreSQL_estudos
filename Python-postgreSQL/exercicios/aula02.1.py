import psycopg

with psycopg.connect(" host=localhost dbname=treino user=app_user password=senha123 port=5432") as conexao:

    try:
        resultado = conexao.execute("SELECT * FROM clientes ORDER BY id asc;")

        for linha in resultado:
            print(linha)

        conexao.execute("INSERT INTO clientes(nome,email,telefone) VALUES(%s, %s, %s);", ('python3', 'python3@gmail.com','(83) 99999-9999') )

        print("\n" * 3)

        resultado = conexao.execute("SELECT * FROM clientes ORDER BY id asc;")

        for linha in resultado:
            print(linha)

        conexao.rollback()

    except Exception as erro:
        print(f"Houve um erro. ERRO: {erro}")
        conexao.rollback()