SELECT 
	id,
    titulo,
    valor,
	CASE
		WHEN valor >= 4000 THEN 'GRANDE'
    	WHEN valor >= 2000 THEN 'MÉDIO'
    	ELSE 'PEQUENO'
	END AS porte
FROM projetos
ORDER BY valor DESC;