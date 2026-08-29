import psycopg2

# abre a conexão com o banco de dados
with psycopg2.connect(
    host="localhost", 
    dbname="treino", #nobe do DATABASE
    user="app_user",
    password="senha123",
    port="5432"
) as conexao:

    # Dentro do with para fechar a conexão automanticamente assim que terminar os comandos
    with conexao.cursor() as cursor:
        # o execute roda um comando
        cursor.execute(
            "SELECT * FROM clientes"
        )

        # O fetchall retorna o resultado de um READ, do caso do SELECT
        resultado = cursor.fetchall()

        for linha in resultado:
            print(linha)

        # Colocando novos dados dentro do banco de dados
        cursor.execute(
        "INSERT INTO clientes(nome, email, telefone) VALUES(%s, %s, %s);",
        ('python2', 'python2@gmail.com','(83) 99999-9999') # coloca em uma tupla
        )
        # Como não retorna nada n precisa do fetchall

        print("\n"*3)

        cursor.execute(
        "SELECT * FROM clientes"
        )

        resultado = cursor.fetchall()
        for linha in resultado:
            print(linha)

        # Para enviar os comandos efetivamente para o banco de dados
        conexao.commit()
        # conexao.rollback()
        