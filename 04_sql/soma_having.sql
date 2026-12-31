SELECT cliente_id, SUM(valor) AS total_por_id
FROM projetos
GROUP BY cliente_id
HAVING SUM(valor) > 3000
ORDER BY cliente_id;