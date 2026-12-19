SELECT p.titulo, c.nome 
FROM projetos AS p
INNER JOIN clientes AS c ON p.cliente_id = c.id;