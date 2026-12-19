CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    segmento VARCHAR(50) NOT NULL
);

CREATE TABLE projetos (
    id SERIAL PRIMARY KEY,
    cliente_id INT NOT NULL REFERENCES clientes(id),
    titulo VARCHAR(100) NOT NULL,
    tipo VARCHAR(40) NOT NULL,
    valor NUMERIC(10, 2) NOT NULL,
    status VARCHAR(20) NOT NULL
);

CREATE TABLE pagamentos (
    id SERIAL PRIMARY KEY,
    projeto_id INT NOT NULL REFERENCES projetos(id),
    valor_pago NUMERIC(10, 2) NOT NULL CHECK(valor_pago > 0),
    data_pagamento DATE NOT NULL
);

INSERT INTO clientes (nome, segmento) VALUES
    ('Oficina Torque', 'Mecânica'),
    ('Clínica Vitalis', 'Saúde'),
    ('Casa do Grão', 'Alimentação'),
    ('Studio Forma', 'Arquitetura'),
    ('Mercado Bom Preço', 'Varejo'),
    ('Loja Urbano', 'Moda');

INSERT INTO projetos (cliente_id, titulo, tipo, valor, status) VALUES
    (1, 'Sistema de Ordens de Serviços', 'ERP', 3800.00, 'CONCLUIDO'),
    (2, 'Agendamento Online de Consultas', 'SaaS', 2400.00, 'EM ANDAMENTO'),
    (3, 'Loja Virtual de Cafés Especiais', 'E-commerce', 4500.00, 'CONCLUIDO'),
    (4, 'Portfólio Interativo', 'Landing Page', 1500.00, 'CONCLUIDO'),
    (5, 'Frente de Caixa e Estoque', 'ERP', 5200.00, 'EM ANDAMENTO'),
    (1, 'Bot de Orçamento no WhatsApp', 'Automação', 1100.00, 'PROPOSTA'),
    (3, 'Cardápio Digital com QR Code', 'SaaS', 1900.00, 'EM ANDAMENTO'),
    (2, 'Página de Captação de Pacientes', 'Landing Page', 1200.00, 'PROPOSTA');

INSERT INTO pagamentos (projeto_id, valor_pago, data_pagamento) VALUES
    (1, 1900.00, '2026-10-10'),
    (1, 1900.00, '2026-11-05'),
    (2, 1200.00, '2026-11-20'),
    (3, 2250.00, '2026-10-28'),
    (3, 2250.00, '2026-11-28'),
    (4, 1500.00, '2026-12-02'),
    (5, 2600.00, '2026-12-12');