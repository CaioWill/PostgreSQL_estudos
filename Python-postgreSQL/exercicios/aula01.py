import psycopg2

# "with" garante que a conexão FECHA sozinha ao final do bloco, mesmo se der erro no meio
with psycopg2.connect(
    host="localhost",
    dbname="treino",
    user="app_user",
    password="senha123",
    port="5432"
) as conexao:
    # outro "with" aninhado, agora pro cursor
    with conexao.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM produtos " \
            "ORDER BY id asc;"
            )
        resultados = cursor.fetchall()
        for linha in resultados:
            print(linha[1])

# Aqui fora do "with", a conexão e o cursor já foram fechados automaticamente