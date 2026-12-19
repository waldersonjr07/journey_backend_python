SELECT p.titulo, pg.valor_pago, pg.data_pagamento
FROM projetos AS p
INNER JOIN pagamentos AS pg ON p.id = pg.projeto_id