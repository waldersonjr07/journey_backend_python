SELECT c.nome, p.titulo
FROM clientes AS c
LEFT JOIN projetos AS p
    ON c.id = p.cliente_id
WHERE p.id IS NULL