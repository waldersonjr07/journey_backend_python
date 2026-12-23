SELECT p.titulo, c.nome 
FROM projetos AS p
INNER JOIN clientes AS c ON c.id = p.cliente_id
WHERE p.status = 'CONCLUIDO'