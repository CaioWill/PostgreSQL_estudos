# Projeto Final — Sistema de Biblioteca

> Objetivo: construir um mini sistema de biblioteca, no PostgreSQL + Python (psycopg2 ou psycopg3, à sua escolha), aplicando praticamente tudo que foi visto no curso. Não tem "gabarito único" — várias decisões de modelagem são suas. O importante é você justificar as escolhas usando os conceitos das aulas.

---

## Parte 1 — Modelagem do banco (Blocos 2, 3, 4)

Crie as seguintes tabelas, decidindo você mesmo os tipos de dado corretos (revise a Aula 06 se precisar):

1. **`autores`**: nome, nacionalidade, data de nascimento.
2. **`livros`**: título, ano de publicação, preço, quantidade em estoque, um campo indicando se está disponível para empréstimo (pense no tipo certo pra isso), e uma referência a um autor (Foreign Key — Aula 11).
3. **`membros`**: nome, email (não pode repetir), telefone, data de cadastro (preenchida automaticamente).
4. **`emprestimos`**: referência a um livro, referência a um membro, data do empréstimo (automática), data prevista de devolução, data de devolução real (pode ficar vazia até devolver), e um status que só pode ser um de poucos valores específicos (pense em qual constraint garante isso — Aula 11).

**Requisitos extras de modelagem:**
- Um livro não pode ter preço negativo (constraint).
- Um empréstimo não pode existir para um `livro_id` ou `membro_id` que não existam de verdade (Foreign Key).
- Decida se algum `ON DELETE CASCADE` faz sentido em algum relacionamento, e justifique por quê (ou por que não).

## Parte 2 — Índices (Bloco 4)

- Crie pelo menos um índice numa coluna que você imagina ser muito consultada no dia a dia do sistema (ex: busca de livro por título).
- Use `EXPLAIN ANALYZE` pra comparar uma busca antes e depois do índice (pode popular a tabela `livros` com muitos registros de teste pra ficar visível, igual fizemos na Aula 13, usando `generate_series`).

## Parte 3 — Dado semi-estruturado (Bloco 5)

- Adicione uma coluna `JSONB` em `livros` chamada `metadados`, pra guardar informações variáveis por livro (ex: `{"editora": "...", "idioma": "...", "tags": [...]}`).
- Escreva pelo menos uma query usando `->>` e uma usando `@>` pra filtrar livros por esses metadados.
- Crie um índice GIN nessa coluna.

## Parte 4 — Views, Function e Trigger (Bloco 6)

1. Crie uma **view** chamada `vw_emprestimos_ativos` que mostra todos os empréstimos que ainda não foram devolvidos, já trazendo o nome do livro e do membro (via JOIN).
2. Crie uma **function** chamada `total_emprestimos_membro(id_membro)` que retorna quantos empréstimos aquele membro já fez no total.
3. Crie uma **trigger** que, toda vez que um empréstimo é marcado como devolvido (`UPDATE` mudando o status), automaticamente aumenta a `quantidade em estoque` do livro em 1 — e outra (ou a mesma, pensada em conjunto) que diminui o estoque em 1 quando um novo empréstimo é criado.

## Parte 5 — Transação (Bloco 7)

Escreva uma operação de **"realizar empréstimo"** que faça, dentro de uma única transação:
1. Verifica se o livro tem estoque disponível.
2. Se tiver, insere o novo empréstimo.
3. Se não tiver, a transação deve ser cancelada (`ROLLBACK`) sem inserir nada.

Pense em por que isso precisa estar dentro de uma transação, e não como comandos soltos.

## Parte 6 — Extensão (Bloco 8)

- Use `pg_trgm` pra permitir uma busca de livro por título mesmo com erro de digitação (como fizemos na Aula 24 com produtos).

## Parte 7 — Python (Bloco 9)

Escreva um script Python (psycopg2 ou psycopg3) que funciona como um pequeno "menu" de terminal, com pelo menos estas operações:

1. Cadastrar um novo livro (incluindo os `metadados` em JSONB).
2. Cadastrar um novo membro.
3. Realizar um empréstimo (chamando a lógica da Parte 5 — pode ser via function/procedure no banco, ou via transação feita direto em Python, sua escolha).
4. Marcar um empréstimo como devolvido.
5. Listar todos os empréstimos ativos (usando a view da Parte 4).
6. Buscar um livro por título, tolerando erro de digitação (usando o `pg_trgm` da Parte 6).

**Requisitos do script:**
- Use `try/except` com `rollback()` em pelo menos as operações que escrevem no banco (Parte 5 em diante).
- Use parametrização (`%s`) em toda query — nunca concatene valores direto na string SQL.
- Pelo menos uma operação deve usar `Json`/`Jsonb` pra inserir dado semi-estruturado.

---

## Como validar seu próprio trabalho

Ao terminar, você deve conseguir responder "sim" pra cada pergunta:
- Meu banco impede um livro com preço negativo? (teste inserindo um errado de propósito)
- Meu banco impede um empréstimo de livro/membro que não existe? (teste)
- Minha trigger realmente atualiza o estoque automaticamente, sem eu precisar fazer isso manualmente no Python?
- Se eu tentar emprestar um livro sem estoque, a transação é cancelada e nada fica "pela metade" no banco?
- Meu script Python nunca deixa uma transação "pendurada" se der erro no meio?

Quando terminar (ou travar em algum ponto), me chama.
