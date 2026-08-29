# comando universal para selecionar uma coluna ou mais de uma tabela
**SELECT** nome da coluna -> seleciona a coluna
-- SQl Server, Postgres, oracl, MySql
**fROM** o nome da tabela -> seleciona a tabela

# DISTINCT | DISTINTOS -> remover dados repetidos
**SELECT DISTINCT** coluna01, coluna02
**FROM** nome da tabema

___exercicio resposta__: 1.206 sobrenomes
    SELECT DISTINCT LastName
    FROM person.person

# AS | COMO -> renomar uma coluna, dar apelido a uma coluna, select, agregacao
___exercicio GERAIS resposta__:
    SELECT TOP 10 FirstName AS 'Primeiro Nome', LastName AS 'Sobre Nome'
    FROM Person.Person
    ORDER BY FirstName asc, LastName asc

___exercicio GERAIS resposta__:
    SELECT TOP 10 ProductNumber AS 'Numero do Produto'
    FROM Production.Product

___exercicio GERAIS resposta__:
    SELECT TOP 10 UnitPrice AS 'Preco Unitario' 
    FROM Sales.SalesOrderDetail

# TOP -> Ele limita a quantidade de dados que retorna de um select
SELECT **TOP** (valor) (nome da coluna) EX: SELECT __TOP 10 *__ -> top 10 com todas as colunas


# WHERE | ONDE ->

SELECT coluna
FROM nome da tabela
WHERE condicao -> colocar a coluna e a condicao na frente

    SELECT *
    FROM person.person
    WHERE LastName = 'miller' and FirstName = 'anna'

# Operadores Logicos
- mesmos operadores das linguangems de programacao
    os diferentes sao:
    - <> diferente
    - = igual
- nao da para juntar operadores ex: 2000 > ListPrice > 1500. Teria que ser WHERE ListPrice > 1500 and ListPrice < 2000

    # BETWEEN | ENTRE -> e usado para encontrar um valor entre os valores minimos e um valor maximos - ENTRE algo
    **SELECT** coluna
    **FROM** tabela
    **WERE** coluna **between** valo1 **and** valor2 -> WERE coluna between 10 and 20 -> retorna os valores entre 10 a 20

    EX:
    SELECT *
    FROM HumanResources.Employee
    WHERE HireDate between '2009/01/01' and '2010/01/01'

    # NOT -> Usado para remover os valores -> NOT between 10 and 20 -> remove os valores entre 10 a 20
    - usado em qualque operador logico

    # IN -> procura os valores determinados
    SELECT *
    FROM person.Person
    WHERE BusinessEntityID **in (2,7,13)**
    - Irar retornar os com os valores com (2,7,13)

    # LIKE -> usado para buscar valores quando voce so lembra uma parte deles, usado para procurar nomes
    SELECT *
    FROM person.Person
    WHERE FirstName **LIKE 'ovi%'**
    - 'ovi%' -> retorna todos os valores da coluna que comeca com ovi - o % quer dizer que nao importa oque vem depois
    - '%to' -> retornaria nomes que terminam com to
    - '%essa%' -> no meio da combinacao
    - 'ro_' -> o _ substitue so um caracter -> Aeron -> ro_ n so o n

    # DATEPART (YEAR, DAY, MONTH ...) -> funcao para processar dados de datas e retonar o valor desejado
    SELECT p.FirstName, DATEPART(YEAR, BirthDate) as 'Ano de Nascimento'
    FROM HumanResources.Employee A
    JOIN Person.Person p on a.BusinessEntityID = p.BusinessEntityID
    ORDER BY 'Ano de Nascimento'
    - ele filtra a data para somente o valor desejado


___exercicio resposta__: 4 linahs
    SELECT Name
    FROM Production.Product
    where weight > 500 and Weight < 700

___exercicio resposta__: 28
    SELECT *
    FROM HumanResources.Employee
    WHERE MaritalStatus = 'M' and SalariedFlag = 1

___exercicio resposta__: peter0@adventure-works.com
    SELECT *
    FROM Person.Person
    WHERE FirstName = 'Peter' and LastName = 'Krebs'

___exercicio resposta__:
    SELECT *
    FROM Person.EmailAddress
    WHERE BusinessEntityID = 26


# ORDER BY | ORDERNAR-> ordene os resultados por alguma coluna por ordem cresente ou decrescente -> ordem alfabetica, numerica ...
SELECT coluna01, coluna02
FROM tabela
**ORDER BY** coluna01 **asc/desc**
- Pode filtrar mais de uma coluna:
**ORDER BY** coluna01 asc, coluna02 desc

___exercicio resposta__:
    SELECT TOP 10 ProductID
    FROM Production.Product
    ORDER BY ListPrice desc

___exercicio resposta__:
    SELECT TOP 4 ProductID, Name, ProductNumber
    FROM Production.Product
    ORDER BY ProductID asc

___exercicio resposta__:
    SELECT ProductID, AVG(OrderQty) as 'Quantidade' 
    FROM Sales.SalesOrderDetail
    GROUP BY ProductID

# OPERADORES MATEMATICOS
SELECT LineTotal / UnitPrice
FROM Sales.SalesOrderDetail
   - | + | - | / | * |
   - **ROUND()** -> Arredonda os valores
   - **SQRT()** -> Raiz Quadrada
   - MAX | MIN | AVG | COUNT

   #  MIN - MAX - SUM -  AVG
   - Agregacao - agregam ou combinam dados de uma tabela em um resultado so
   - MIN - mini valor da coluna
   - MAX - maximo valor da coluna
   - SUM - soma dos valores da coluna
   - AVG - Media dos valores da coluna


   # COUNT | CONTAR -> ele retornar o numero de linhas, no caso o valor 
   SELECT COUNT(*) -> contagem de todas as linhas das colunas - (especificar aqui a coluna) - Se nao tiver um valor cadatrado ele nao retorna
   FROM tabela

   ___exercicio resposta__: 504
       SELECT COUNT(*)
       FROM Production.Product

   ___exercicio resposta__: 211
       SELECT COUNT(Size)
       FROM Production.Product

   ___exercicio resposta__: 18
       SELECT COUNT(DISTINCT Size)
       FROM Production.Product

# TIPOS DE DADOS
- BOLEANOS - BIT -> Por padrao e NULL, pode receber 1 e 0, TRUE and FALSE

- CARACTERES - CHAR -> Permite Incerir uma quantidade fixa de caracteres, 10|50, porem se vc colcar uma vlor mais alto do que o inceriso ele ainda vai ocupar o valor colocado na memoria
   - VARCHAR | NVARCHAR -> permite mesma coisa de cima porem agora ele so vai ocupar o espaco na memoria do tamanho da string

- NUMEROS - INT | FLOAT
    - **INT**
        - TINYINT -> 1 bit
        - SMALLINT - 2 bit
        - INT - 3 bit -> padrao pra se usar
        - BIGINT - 4 bit -> so para contas muito grandes, muito mesmo

    - **FLOAT**
        - FLOAT - igual o float do python so que aqui ele tem um limite de ate 15 casas decimais
        - REAL - mesma coisa do float
        - NUMERIC(x , y) -> x e o tamanho totao do numero contando com as casas flutoantes, e y o valor depois, EX: (5,2) = 123,12

   - TEMPORAIS
        - **DATE** - Armazena o dado no formato de AAAA/MM/DD -> Ano - mes - dia
        - **DATETIME** - Armazena data e hora - AAAA/MM/DD:hh:mm:ss -> Ano - mes - dia - hora - min - sec
        - DATETIME2 - AAAA/MM/DD:hh:mm:mlss -> milisegundos
        - SMALLDATETIME - AAAA/MM/DD:hh:mm:ss -> limite de '1900-01-01:00:00:00' ate '2079-06-06:23:59:59'
        - **TIME** - hora:min:mili.sec -> limite de '00:00:00.0000000' ate '23:59:59.9999999'
        - **DATETIMEOFFSET** - Armazena as datas e horas so que inclui **fusuorario**


# MANIPULACAO DE STRING -> Parecida com python
   SELECT **CONCAT(FirstName, ' ',LastName)**
   FROM person.Person
   -- Igual a concatenacao do python, no caso seria como uma print

   SELECT **UPPER(FirstName)**
   FROM Person.Person
 
   SELECT **LOWER(FirstName)**
   FROM Person.Person

   SELECT FirstName, **LEN(FirstName)**
   FROM Person.Person
   ORDER BY **LEN(FirstName)** asc

   SELECT FirstName, **SUBSTRING(FirstName, 1, 3)**
   FROM Person.Person
   --   Ele funciona como um indici do FOR, ele vai pegar a string passada e retonar de onde vc colocou para iniciar
   -- e o valor que voce coloque que ele retornace (FirstName, 1,3) 1 -> onde comeca | 3 -> quantas letras

   SELECT ProductNumber, **REPLACE(ProductNumber, '-', '#')**
   FROM Production.Product
   -- Igual o replace do python.


# GROUP BY | GRUPO DE -> DIVIDe o resultado da pesquisa em grupos
- Ele agrupa os valores iguais da primeira coluna e cria uma segunda coluna com os valores da funcao de agregacao(MIN, MAX, SUM, AVG)
- nele voce vai colocar a primeira coluna, a que vai agrupar os valores iguais
    SELECT coluna1, SUM(coluna2)
    FROM nomedatabela
    GRUP BY coluna01

__EX__:
    SELECT ProductID, COUNT(ProductID) AS 'Quantidade de vendas'
    FROM Sales.SalesOrderDetail
    GROUP BY ProductID
- Retorna quanto produtos com o mesmo id foram vendidos 

___exercicio resposta__:
    SELECT MiddleName, COUNT(MiddleName) AS 'Quantidade'
    FROM Person.Person
    GROUP BY MiddleName
    ORDER BY MiddleName asc

-- no caso ele tem a coluna principal como base, pegar os valores iguas da coluna principal
-- juntando eles e na segunda ele faz oque a funcao de agregacao manda - sum - count
-- da pra colocar mais de uma funcao de agregacao

___exercicio resposta__:
    SELECT ProductID, count(ProductID) 'Contagem',
    AVG(OrderQty) AS 'Quantidade'
    FROM Production.WorkOrder
    GROUP BY ProductID
    ORDER BY AVG(OrderQty)

# EXERCICIOS GERAIS

___exercicio GERAIS resposta__: 39
    SELECT COUNT(ListPrice)
    FROM Production.Product
    WHERE ListPrice > 1500

___exercicio GERAIS resposta__: 1187
    SELECT COUNT(LastName)
    FROM Person.Person
    WHERE LastName LIKE 'p%'

___exercicio GERAIS resposta__: 575
    SELECT COUNT(DISTINCT City)
    FROM Person.Address

___exercicio GERAIS resposta__: 575
    SELECT DISTINCT City
    FROM person.Address

___exercicio GERAIS resposta__:
    SELECT *
    FROM Production.Product
    WHERE Color = 'red' and ListPrice between 500 and 1000

___exercicio GERAIS resposta__:
    SELECT COUNT(Name)
    FROM Production.Product
    WHERE Name like '%road%'

# HAVING | TENDO -> e usando com group by para filtrar os dados agrupados
- e um here para dados agrupados | Diferenra do where e que ele e aplicado  depois os dados serem agrupados
SELECT coluna1, SUM(coluna2)
FROM tabela
GROUP BY coluna1
HAVING condicao

___exercicio resposta__:
    SELECT StateProvinceID, COUNT(StateProvinceID) as 'Quantidade'
    FROM person.Address
    GROUP BY StateProvinceID
    HAVING COUNT(StateProvinceID) > 1000


# JOIN | JUNTAR -> 
- **INTERNO | INNER JOIN** -> juntar informacoes de tabelas diferentes, nomear as tabelar para facilitar e nao dar conflito
    - PRIMEIRO VC coloca o id da primeira tabela, depois as informacoes da primeira tabela, ai vc colocar a informacao da segunda tabela, ai em INNER JOIN vc colocar o nome da segunda tabela On as duas colunas em comum

    SELECT p.BusinessEntityID ,p.FirstName, p.LastName, pe.EmailAddress
    FROM Person.Person as p
    INNER JOIN Person.EmailAddress AS pe ON **p.BusinessEntityID  = pe.BusinessEntityID ** -> numero em comum

    - SE tirar os nomes das colunas junta as duas tabelas
    SELECT TOP 10 *
    from Production.Product AS p
    INNER JOIN Production.ProductSubcategory AS pp ON p.ProductSubcategoryID = pp.ProductSubcategoryID

___exercicio resposta__:
    SELECT TOP 10 p.BusinessEntityID ,p.PhoneNumber,pp.Name
    FROM person.PersonPhone AS p
    INNER JOIN person.PhoneNumberType AS pp ON p.PhoneNumberTypeID = pp.PhoneNumberTypeID

___exercicio resposta__:
    SELECT TOP 10 a.AddressID, a.City, a.StateProvinceID ,s.Name
    FROM person.Address AS a
    INNER JOIN person.StateProvince AS s on a.StateProvinceID = s.StateProvinceID


- **OUTER JOIN**
-  **SELF JOIN**


# CRUD -> CREATE, UPDATE DELETE

# CREATE TABLE - Criacao de novas tabelas
    CRIAR COLUNA
    Nome_da_coluna Tipo_do_dado(INT, VARCHAR,Float,DateTime)  RESTRICAO
    
   # Restricoes
   - NOT NULL - n permite nulos
   - UNIQUE - Nao permite valores repetidos na mesma coluna
   - PRIMARY KET - juncao dos dois de cima - cria a coluna de ID - Identificacao
   - FOREIGN KEy - A PRIMARY KEY de outra tablela
   - CHECK - forma de aplicar restricoes especifica = valores acima de 10, resticao de idade, maximo de 10 caracteres
   - DEFAULT - valor padrao para coluna para todas a linhas caso n tenha um valor especifico
   - CHECK

EX:
    CREATE TABLE Video(
        VideoID INT **PRIMARY KEY**,
        Nome VARCHAR(150) **NOT NULL**,
        Vizualizações **INT DEFAULT** 0,
        Likes **INT DEFAULT** 0,
        Dislakes **INT DEFAULT** 0,
        Duração **INT NOT NULL**,
        CanalID **INT FOREIGN KEY REFERENCES** Canal(CanalID)
    );

# CHECK CONSTRAINT -> restricoes sobre valores

    CREATE TABLE Carteiradedemotorista(
        ID INT PRIMARY KEY,
        Nome VARCHAR(255) NOT NULL,
        Idade INT CHECK (Idade >= 18 )

    )

    SELECT * FROM Carteiradedemotorista

    INSERT INTO Carteiradedemotorista(ID, NOME, IDADE)
    VALUES (1,'teste',18)


# CHAVE PRIMARIA E ESTRANGEIRA - TABELA PAI - uma tabela pode ter mais de uma chave
- Uma chave primaria - PRIMARY KEY - e uma coluna ou um grupo de coluna usada para indentificar uma linha de uma tabela
- seria a coluna com o ID  que n se repete, o id que e unico para cada usuario
- Chave estrangeira e uma PRIMARY KEY de outra tabela(TABELA REFERENCIADORA - TABELA Filho), no caso estrangeira
- CHAVE estrangeira - e uma coluna ou grupo em uma tabela que indetifica unicamente uma linha em outra tabela, ela e apenas uma referencia


# INSERT INTO - para inserir dados em uma tabela ou riar uma nova
INSERT INTO nome_da_tabela(coluna1, coluna2)
VALUES(valor1,valor2) -> linha 1
VALUES(valor1,valor2) -> linha 2
VALUES(valor1,valor2) -> linha 3 ...

INSERT INTO tabelaA(Coluna1)
SELECT coluna2
FROM TabelaB

- informacoes de outra tabela em uma table ja existente

EX:
    INSERT INTO Aula(ID, Nome)
    VALUES
    (2, 'Python'),
    (3, 'Git'),
    (4, 'API')

- CRIAR UMA TABELA COPIANDO OUTRA TABELA - **SELECT * INTO Tabela2 FROM Tabela1**

- Inserir dados de uma tabela em outra:
    INSERT INTO tabela1(Coluna 1, coluna2, ...)
    SELECT *
    FROM Tabela2


# UPDATE -> Atualiza uma linha ou todas do banco de dados
UPDATE Tabela1
SET Coluna1 = Valor1,
    Coluna2 = Valor2
WHERE Consicao -> aqui e onde voce coloca a condicao para alterar somente uma linha e nao todas

EX:
UPDATE Teste
SET ID = 3,
	Nome = 'vava'
WHERE ID = 4

# DELETE -> Deleta dados
**DELETE FROM** Nome_da_Tabela
**WHERE** Condicao -> para nao apagar tudo -> pode pegar uma codicao de somente uma coluna pq ai ele vai apagar a linha toda

# ALTER TABLE -> Alterar a estrutura de uma tabela - Colunas
ALTER TABLE nome_da_Tabela
ACAO

- Adicionar, remover, alterar
- SET VALUES DEFAULT FOR uma coluna
- ADD or REMOVE restricoes de uma coluna
- RENAME uma tabela

ADD
ALTER


**DESAFIO:**

CREATE TABLE Teste(
	ID INT PRIMARY KEY,
	Nome VARCHAR(100) NOT NULL,
	valor FLOAT NOT NULL
)

SELECT * FROM Teste

INSERT INTO Teste(ID, Nome, valor)
VALUES(1, 'will', 3.44),
	  (2, 'tony', 2.44),
	  (3, 'havy', 4.44)

**ALTER TABLE** Teste
**ALTER COLUMN** valor INT NOT NULL

**EXEC** sp_rename 'teste.valor', 'Valor2', 'COLUMN'
SELECT * FROM Teste


EXEC sp_rename 'Teste', 'Nomes'
SELECT * FROM Nomes

# DROP -> Excluir uma tabela
DROP TABLE nome_da_tabela

# TRUNCATE -> APAGA todo o conteudo da tabela
TRUNCATE TABLE Nome da tabela

**DESAFIO:**
    INSERT INTO Teste1(id, Nome)
    VALUES (1, 'oi'), (2, 'will'), (3, 'Tony')

    SELECT * FROM Teste1

    SELECT * FROM Profissao

    INSERT INTO Profissao(id, Nome, ID_NOME)
    VALUES (1,'GARI', 2), (2, 'professor', 3), (3, 'ENGENHERO', 3)

    SELECT t.Nome, p.Nome
    FROM Teste1 t
    INNER JOIN profissao p ON t.id = p.ID_NOME
    ORDER BY t.nome asc

    UPDATE profissao
    SET nome = 'Professor'
    WHERE id = 2

    UPDATE profissao
    SET nome = 'Engenheiro'
    WHERE id = 3

    UPDATE profissao
    SET ID_NOME = 1
    WHERE id = 2

    UPDATE teste1
    SET NOME = 'Will'
    WHERE id = 2

    DROP TABLE profissao
    TRUNCATE TABLE teste1

# VIEW -  CRIA uma tabela de visualizacao, no caso voce pega uma tabela, escolhe as colunas nessesarias e cria essa tabela de visualizacao
CREATE VIEW [Pessoas Simplificado] AS
SELECT Firstname, Middlename, Lastname
FROM person.person
WHERE title = 'Ms.'

- chama a view
select * FROM [Pessoas Simplificado]

- 