CREATE TABLE Produtos(
    id SERIAL PRIMARY KEY,
    Nome TEXT NOT NULL,
    Preco NUMERIC(10,2) NOT NULL
);

INSERT INTO Produtos(Nome, Preco) VALUES
    ('Caneta', 2.50),
    ('Caderno', 15.90),
    ('Mochila', 40.20);
