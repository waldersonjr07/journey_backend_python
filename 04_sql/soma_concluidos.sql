SELECT cliente_id, SUM(valor) AS total_id
FROM projetos
WHERE status = 'CONCLUIDO'
GROUP BY cliente_id
ORDER BY cliente_id;