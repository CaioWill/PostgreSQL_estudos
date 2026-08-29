-- Criação das tabelas
CREATE TABLE autores(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome TEXT UNIQUE NOT NULL,
    nacionalidade TEXT NOT NULL,
    nascimento DATE NOT NULL
    );

CREATE TABLE livros(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo TEXT UNIQUE NOT NULL,
    Publicação DATE NOT NULL,
    Preço NUMERIC(4,2) CHECK(Preço >= 0) NOT NULL,
    Estoque NUMERIC CHECK(estoque >= 0) NOT NULL,
    Disponivel BOOLEAN GENERATED ALWAYS AS (estoque > 0) STORED,
    autor_id INTEGER REFERENCES autores(id) NOT NULL
    );

CREATE TABLE membros(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    telefone TEXT UNIQUE NOT NULL,
    Cadastro TIMESTAMPTZ DEFAULT now()
    );

CREATE TABLE emprestimos(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    livro_id INTEGER REFERENCES livros(id) NOT NULL,
    membro_id INTEGER REFERENCES membros(id) ON DELETE CASCADE NOT NULL,
    data_emprestimo TIMESTAMPTZ DEFAULT now(),
    data_devolução DATE NOT NULL,
    data_devolvido DATE,
    status TEXT CHECK(status IN ('pendente', 'devolvido', 'vencido')) NOT NULL
    );


-- Criação das FUNCTIONS and TRIGGER
CREATE OR REPLACE FUNCTION emprestimos_estoque()
RETURNS TRIGGER AS $$
BEGIN

    UPDATE livros 
    SET estoque = estoque - 1 
    WHERE id = NEW.livro_id;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_emprestimos_estoque
AFTER INSERT ON emprestimos
FOR EACH ROW
EXECUTE FUNCTION emprestimos_estoque();


CREATE OR REPLACE FUNCTION emprestimos_estoque_2()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.status = 'devolvido' THEN
        UPDATE livros
        SET estoque = estoque + 1
        WHERE id = NEW.livro_id;

    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;


CREATE TRIGGER trg_emprestimos_estoque_2
BEFORE UPDATE ON emprestimos
FOR EACH ROW
EXECUTE FUNCTION emprestimos_estoque_2();


CREATE OR REPLACE FUNCTION total_emprestimos_membro(id_membro INT)
RETURNS TABLE(
    membro_nome TEXT,
    titulo_livro TEXT,
    status TEXT
) AS $$
BEGIN

    RETURN QUERY
    SELECT m.nome, l.titulo, e.status
    FROM emprestimos e
    JOIN membros m ON e.membro_id = m.id
    JOIN livros l on e.livro_id = l.id
    WHERE e.membro_id = id_membro;


END;
$$ LANGUAGE plpgsql;


-- Alterações de colunas e criação de index e views
ALTER TABLE livros ADD COLUMN metadados JSONB;

CREATE INDEX titulo_livro ON livros(titulo);

CREATE VIEW emprestimos_ativos AS
SELECT m.nome AS membro_nome, l.titulo, e.status, e.data_devolução
FROM emprestimos e
JOIN membros m ON m.id = e.membro_id
JOIN livros l on l.id = e.livro_id
WHERE e.status = 'pendente' or e.status = 'vencido';


ALTER TABLE emprestimos 
ALTER COLUMN status SET DEFAULT 'pendente';


--Adicionando exetensões
CREATE EXTENSION IF NOT EXISTS pg_trgm;    

SELECT * FROM emprestimos
WHERE status % 'pedente';


-- Adicionando dados para teste
INSERT INTO autores(nome, nacionalidade, nascimento) VALUES('Anthony', 'Brasileiro', '2005-03-28'),
('Havyla', 'Canadense', '2007-06-26'), 
('Ana', 'Estadunidense', '2006-12-17'), 
('Pedro', 'Austriaco', '2005-01-21');


INSERT INTO membros(nome, email, telefone) 
VALUES('Vitoria','vivi123@gmail.com', '(99) 99999-9999'),
('João','joao_3@gmail.com', '(99) 99999-9998'),
('Emily','milly@gmail.com', '(99) 99999-9997'),
('Roberta','bob1515@gmail.com', '(99) 99999-9996'),
('Luiz','Zeka_karatekid@gmail.com', '(99) 99999-9995')


INSERT INTO livros(titulo, Publicação, Preço, estoque, autor_id) 
VALUES('Os Contos de Nada', '2025-04-13', 20.50 , 2, 1),
('Narnia', '2026-03-21',  30, 4, 3),
('Solo Leveling', '2024-07-12', 35, 2, 2),
('A Bela e a Fera', '2023-03-28', 40 , 1, 4),
('Miseraveis', '2020-02-22', 50 , 0, 5);


INSERT INTO emprestimos(livro_id, membro_id, data_devolução, status) 
VALUES(1, 4, '2026-08-31', 'pendente'),
(2,4,'2026-08-31', 'pendente'),
(1,3,'2026-08-31', 'pendente'),
(3,5,'2026-08-31', 'pendente'),
(4,6,'2026-09-01', 'pendente');

UPDATE emprestimos SET status = 'devolvido' WHERE id = 16;



UPDATE emprestimos SET status = 'devolvido', data_devolução = NOW() 
WHERE id_membro = %s AND id_livro = %s;