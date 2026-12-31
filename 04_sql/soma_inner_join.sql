SELECT c.id, c.nome, SUM(p.valor) AS total
FROM clientes AS c
INNER JOIN projetos AS p
	ON c.id = p.cliente_id
WHERE p.status IN ('CONCLUIDO', 'EM ANDAMENTO')
GROUP BY c.id, c.nome
HAVING SUM(p.valor) > 4000;