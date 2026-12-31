SELECT status, COUNT(*) AS quantidade_de_projetos, SUM(valor) AS total
FROM projetos
WHERE valor >= 1500
GROUP BY status
HAVING COUNT(*) >= 2;