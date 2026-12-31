SELECT c.id, c.nome,
	COUNT(DISTINCT p.id) AS qtd_projetos,
	COALESCE(SUM(pg.valor_pago), 0) AS total_pago
FROM clientes AS c
LEFT JOIN projetos AS p
	ON c.id = p.cliente_id
LEFT JOIN pagamentos AS pg
	ON p.id = pg.projeto_id
GROUP BY c.id, c.nome
ORDER BY c.id;