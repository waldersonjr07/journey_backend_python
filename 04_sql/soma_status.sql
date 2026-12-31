SELECT status, SUM(valor) AS total
FROM projetos
GROUP BY status