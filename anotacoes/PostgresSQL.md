# AULA 01
**Metas comandos** - comandos do terminal para navegação
    - Sudo -u postgres psql -> para se conectar com o usuario chefe
    - \l -> mostrar os Data Base
    - \c -> navegar entre os data base
    - \dt -> mostar as tabelas
    - \q -> sair

    - \d Nome_da_tablea -> mostra a estrutura da tabela -> as colunas e suas restricoes
    - \du -> mostra os usuarios que tem acesso ao dt
    - \df -> lista funcoes
    - \dv -> lista as views

    - \x -> Altera o formato de visualizacao das tabelas, separando cada linha em bloco
    - \timing -> Mostra o tempo de execucao dos comandos -> importante futuramente para saber qual é mais rapido


    - \i camino/arquivo.sql -> ele importa um scipt para o psql rodar todos os comandos de uma vez
    - \copy tabela FROM 'arquivo.csv' WITH (FORMAT csv, HEARDER) - importa dados de um arquivo
    - \copy tabela TO 'arquivo.csv' WITH (FORMAT csv, HEADER) - exporta dados para um arquivo
    - \o arquivo.txt - ele envia todo retorno (SELECT) para um arquivo. 

    - .psqlrc -> arquivo qu roda altomaticamente sempre que abrir os psql

# Novos comandos
> Lembrar de sempre que usar um comando SQL terminar com ( ; ) -> para indicar o fim do comando
   **INTEGER** - Tipo realo por tras do serial
   **Serial** - exemplo -> ID SERIAL PRIMARY KEY -> ele coloca os numeros do id automaticamente
   **GENERATED ALWAYS AS IDENTITY** -> mesma coisa do serial
   **TEXT** -> Agora não é mais o varchar
   **TIMESTAMPTZ** -> Variavel de data e hora
   **TSRANGE** -> guarda um intervalo de dois TIMESTAMPS
   **NOW()** -> coloca a data de criação automaticamente - n precisa colocar data

   **BOOLEAN** -> boleano
   **UUID** -> UUID DEFAULT gen_random_uuid()

   - Sistema de paginação
   **LIMIT n** -> mesma coisa do TOP, porem vem por ultimo
   **OFFSET n** -> ele pula as linhas, seue u colocar 2 ele vai pular as duas primeiras linhas
   - dai a paginação

   **||** -> CONCATENAÇÃO
   **DATE_TRUNC('DAY, MONTH, year', coluna_com_a_data)** -> pode ser usado com o GROUP BY para separar vendar por mes

   **COALESCE(coluna, valor_para_mostrar)** -> se o valor for nullo voce pode alterar para mostar outra coisa

   > Qundo for inserir dados em uma tabela, caso tenha uma coluna com UNIQUE(Não pode repetido) - e algum dado esteja repetido, ele resolve o conflito
   **ON CONFLICT**
   EX:
   1: INSERT INTO clientes(nome, email)
   2: VALUES('Will','teste@gmail.com')
   3: *ON CONFLICT (email)* -> caso tenha conflito no email com o UNIQUE
   4: *DO UPDATE SET nome = EXCLUDED.nome* -> EXECUTA esse comando
   > no caso aqui o comando ta dizendo que se tiver conflito ao inves de adicionar so altere o nome

   4: *DO NOTHING* -> caso ao inves de atualizar não queira fazer nada

   [::] -> altera o tipo do valor, ex: ['123'::NUMERIC] -> transforma em um numero
   -> importante quando for fazer filtragens, ja que algums dados vem em formato de TEXT, ai tem que ser alterado
   EX: '2026-17-08'::DATE -> para transformar em data

# Constraints 
    - PRIMARY KEY -> identifica cada linha de forma unica
    - NOT NULL - não permite valores nulos
    - UNIQUE - não permite valores repetidos
    - REFERENCES |FOREIGN KEY| - So o references ja funciona- o valor da coluna precisa existir na tabela estrangeira
    - CHECK - valida uma condição personalizada antes de aceitar o dado
    - ON DELETE CASCADE -> usada com o REFERENCES para sempre que o a linha da tabela de referencia for apagar todos os dados dela na tebela tambem seram apagados altomaticamente

    EX:
   ID `INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY`, -> id, chave unica para cada linha
   cliente_ID `INTEGER REFERENCES cliente(id) ON DELETE CASCADE`, -> FOREIGN KEY
   statos TEXT `CHECK(statos IN('pago', 'pendente', 'cancelado'))`, -> CHECK -> seria tipo um IF
   valor NUMERIC(10,2) `CHECK(valor >= 0)`  NOT NULL -> NUMERIC para valores FLOAT
   );

   - **EXCLUDE USING GIST (condicao)** ->impede que linhas violem uma codição de sobreposição, (horairos marcados para mesma hora)

# INDICES - INDEX
# indices B-tree -> facilita a busca de dados em tabelas com muitos dados
> É interesante usar para tabelas com dados diferentes e grandes, tabelas com dados boleados ou pequenas não tem necessidade.
 - normalmente a leitura de dados é feita sequencial, do inicio da tabela ate o final, já com o b-tree ele vai em cimas dos dados que precisa, não precisando ler tudo
   CREATE [INDEX] nome_do_index ON tabela(coluna) -> cria o index
   [DROP] INDEX nome_do_index -> para apagar um index

   EXPLAIN ANALYZE SEELCT ... -> mostra o plano de execução

   ## Indice Gin 
   > Busca de Arrays, JSONB, ou texto(full text search)
   CREATE [INDEX] nome_indice ON nome_tabela [USING] [GIN(nome_coluna)]


   ## Indice Gist
   > Dados geometrico, ranges, exclusion constraints -> periodo de tempo, 1 as 2 ...
   
   ## Indice BRIN 
   > Tabelas gigantes onde os dados ja esta fisicamente ordenado, logs(ordenado por data e hora) - ou menor e menos preciso

   ## Indice parcial 
   > É um b-tree so que parcial, colocar um WHERE para ele fazer um indice somente nas linhas que voce pediu, com a restrição que foi pedido
   CREATE [INDEX] nome_index ON nome_tabela(nome_coluna) WHERE nome_coluna = 'resticao' -> =, >, <, >= ...

# JSON | JSONB
> JSON é um tipo de arquivo para salvar na memoria do pc e compartilhar entre outros pc por uma api lista, objetos e outros tipos diferenstes, para serem guardados no banco de dados, ele compartilha a estrutura em texto.

> já o JSONB ele processa o JSON e rescreve de forma binaria, permitindo indexação nas tabelas usando o **GIN**

> É usando quando vai fazer tabelas que possue diverentes entradas com varios atributos diferentes, ai para não precisar criar uma coluna para cada atributo de uma categoria, cria uma so coluna tipo JSON ou JSONB e dentro do JSON| JSONB é onde vai ficar os atributos de cada produto, deixando a tabela mais enxunta.

    EX: ('{"tipo": "login", "usuario": {"id": 1, "nome": "Ana"}}')

   # Operadores - JSON|JSONB
   **->** - dados->'tipo' - "login" -> Continua sendo um dado tipo JSON
   **->>** - dados->>'tipo' - login -> Agora é do tipo TEXT, podendo ser usado para comparações: >, <, =, ...

   > Para estruturas aninhadas, no caso um dicionario dentro de outro dicionario
   se eu usar o **->** em usuarios retorna assim : dados->'usuario' - {"id": 1, "nome": "Ana"} - ele retorna a lista.
   **#>** - dados#>'{usuario,nome}' - "Ana" -> 
   **#>>** - dados#>'{usuario,nome}' - Ana

   # Consultas avançadas
   **@>** -> Verifica se o JSONB da esquerda CONTEM o da direita - no caso seria uma comparação
      ex: SELECT * FROM eventos WHERE *dados @> '{"tipo":"login"}'*; lembrando que '{""}' é um JASON
      ex2: SELECT * FROM eventos WHERE *dados @> '{"usuario": {"id": 1}}'*; estrutura aninhada
   **?** -> Verifica se uma chave existe no JSONB (so no nivel mais alto) - no caso não em um objeto no dicionario
      ex: SELECT * FROM eventos WHERE *dados ? 'tipo'*; 
   
   **json_set(coluna, '{caminho}', '"novo valor"')** -> atualiaza um valor especifico sem precisar rescrever tudo
      UPDATE eventos
      SET dados = *jsonb_set(dados, '{usuario,nome}', '"Ana Laura"')*
      WHERE id = 1;

# VIEW - MATERIALIZED VIEW
   - VIEW -> mesma coisa do que no SLQ server;
   - *MATERIALIZED VIEW* -> Salva a VIEW na memoria, assim toda vez que rodar ele vai entregar os dados mais rapidos ja que eles estão na memoria, porem ela *não se atualiza sozinha*
      *REFRESH MATERIALIZED VIEW* nome_da_view -> para *atualizar* uma MATERIALIZED VIEW

# Functions em PL/pgSQL
> Cria um função dentro do DATABASE que pode ser chamada usando o sql
   EX:
   CREATE OR REPLACE [FUNCTION] calcular_desconto(valor NUMERIC, percentual NUMERIC) -> os parametros e seus tipos
   [RETURNS] NUMERIC AS [$$] -> os $$ delimitam o corpo da funcao, onde começa e onde termina - O tipo que vai retornar
   [BEGIN]
      [RETURN] valor - (valor * percentual / 100);
   [END];
   $$ LANGUAGE plpgsql; -> Diz A linguagem da função
    ^ Terminou aqui

   *SELECT calcular_desconto(100, 10)* = 90

    EX2:
   CREATE OR REPLACE [FUNCTION] total_gastos_cliente(id_cliente INTEGER)
   [RETURNS] NUMERIC AS $$ -> se ligar que ess primeiro é RETURNS
   [DECLARE] -> declaração de variaveis que seram usadas somente para a função
   total NUMERIC;
   [BEGIN]
   SELECT COALESCE(SUM(valor), 0) *INTO total* -> envia o resultado do select para total
   FROM pedidos_v2
   WHERE cliente_id = id_cliente;
   [RETURN] total; -> retorna total
   [END;]
   $$ LANGUAGE plpgsql;

   *SELECT total_gastos_cliente(numero do id)* -> para chamar a função

# Trigger
> trigger é uma automoção de uma função, você cria uma função para ser disparar automaticamente assim quel algo acontecer com uma tabela como (UPDADE, ADD, DELETE, ...)

`Criando a função`
   CREATE OR REPLACE FUNCTION atualizar_timestamp()
   RETURNS [TRIGGER] AS $$ -> unica diferença é que agora o valor retornado é em trigger
   BEGIN
      NEW.atualizado_em = NOW(); -> NEW.coluna - o *NEW se refere a linha que vai ser modificada* na coluna tal = NOW()
      RETURN NEW;
   END;
   $$ LANGUAGE plpgsql;

`Criando o trigger`
   CREATE [TRIGGER] trg_atualiza_pedidos -> Comando para criar
   [BEFORE] UPDATE ON pedidos -> Antes que um update acontecer em pedidos | BEFORE, AFTER
   **FOR EACH ROW** -> diz que o trigger roda uma vez por linha afetada, alterada
   **EXECUTE FUNCTION** atualizar_timestamp(); -> diz qual função executar

# Transação e MVCC -> usado para dados importantes para garantir que so sera executado se todos os comandos forem escritos e efetivado.
> MVCC - os valores so seram alterados para todas as telas, quem pedido os dados da tabela alterada, quando a transação for finalizada com o COMMIT

   [BEGIN] -> inicia a transação
   [COMMIT] -> efetua a trasação iniciado no BEGIN | [ROLLBACK] -> desfaz a Transação iniciada no BEGIN
   > Ou voce usa o COMMIT para efetivar a trasação ou o ROLLBACK para cancelar tudo

EX:
   BEGIN;
   UPDATE pedidos_v2 SET valor = 9999 WHERE id = 1;

   SELECT * FROM pedidos_v2;

   ROLLBACK;

   SELECT * FROM pedidos_v2;

   ## Niveis de isolamento - Niveis de isolamento dentro das transações | MVCC
   **READ COMMITTED**
   > esse é o padão, permite que voce veja commit de alterações de transações dentro de sua trasação mesmo que voce ainda não tenha finalizado ela.

   **REPEATABLE READ**
   > Ele tira uma "Foto" fixa no inicio da trasação, no BEGIN onde os dados que voce vai puxar seram sempre os mesmo do inicio da transação
   > relatorio longos, para manter a consistencia de dados, Processos de Backup, Geração de Notas Fiscais / Recibos

   **SERIALIZABLE**
   > Mesma coisa do de cima, porem ele garante qie o resultado final é equivalente a rodas as transações umda de cada vez, em alguma ordem

   [BEGIN] [ISOLATION] [LEVEL] nome_do_nivel de isolamento

# EXPLAIN ANALYZE -> mostra o plano de execução
   EXPLAIN -> mostra o plano de execução sem executar a QUERRY de verdade
   EXPLAIN ANALYZE -> Ele realmente execulta a QUERRY e mostra o plano de execução
      dados importantes, time=.... e o execution time = ...

# VACUUM -> limpa os dados mortos, cach das 
   [VACUUM] nome_tabela -> limpa as linhas mortas das tabelas maualmente
   VACUUM [ANALYZE] tabela -> limpa e atualiza estatisticas do planner
   [AUTOVACUUM] -> o postgres ja tem po padrão o VACUUM automatico, so pra saber que tem mesmo
   [SHOW] AUTOVACUUM -> para verificar se ta ativado


# EXTENSION
   ## pgcrypto -> criptografia de dados, criação de uuid
      - crypt('senha', gen_salt('bf')), gen_random_uuid()

   ## pg_trgm -> criação de index e operados
      - similarity(coluna, 'palavra'), INDEX GIN (coluna gin_trgm_ops)
   ## "uuid-ossp" -> criação de uuid
      - uuid_generate_v4

   CREATE EXTENSION IF NOT EXISTS nome_extesão

   > UUID é o codigo de barras de um produto

# Python e postgreSQL
   pip install psycopg2-binary --break-system-packages

   import psycopg2
   [with]
   [connect()] -> dados da conexão com o BD
   [cursor()] 
   [execute()] -> executar um comando sql
   [commit()]
   [fetchall()] -> retornar os dados do comando sql
   [%s] -> forma parametrizada e segura para passar valores