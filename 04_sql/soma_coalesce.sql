SELECT c.id, c.nome, COALESCE(SUM(p.valor), 0) AS total
FROM clientes AS c
LEFT JOIN projetos AS p 
	ON c.id = p.cliente_id
GROUP BY c.id, c.nome
ORDER BY c.id;