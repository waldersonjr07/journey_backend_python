SELECT c.id, c.nome, COUNT(p.id) AS projetos_qtd
FROM clientes AS c
LEFT JOIN projetos AS p
	ON c.id = p.cliente_id
GROUP BY c.id, c.nome
ORDER BY c.id;