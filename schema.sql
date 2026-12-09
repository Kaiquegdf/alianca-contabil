CREATE TABLE empresas (
    id_empresa INT PRIMARY KEY AUTO_INCREMENT,
    razao_social VARCHAR(120) NOT NULL,
    nome_fantasia VARCHAR(100) NOT NULL,
    cnpj VARCHAR(18) NOT NULL
);

CREATE TABLE plano_contas (
    id_conta INT PRIMARY KEY AUTO_INCREMENT,
    id_empresa INT NOT NULL,
    codigo VARCHAR(20) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    grupo VARCHAR(30) NOT NULL,
    natureza CHAR(1) NOT NULL,
    FOREIGN KEY (id_empresa) REFERENCES empresas(id_empresa)
);

CREATE TABLE lancamentos (
    id_lancamento INT PRIMARY KEY AUTO_INCREMENT,
    id_empresa INT NOT NULL,
    data_lancamento DATE NOT NULL,
    historico VARCHAR(255) NOT NULL,
    valor_total DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (id_empresa) REFERENCES empresas(id_empresa)
);

CREATE TABLE partidas (
    id_partida INT PRIMARY KEY AUTO_INCREMENT,
    id_lancamento INT NOT NULL,
    id_conta INT NOT NULL,
    tipo CHAR(1) NOT NULL,
    valor DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (id_lancamento) REFERENCES lancamentos(id_lancamento),
    FOREIGN KEY (id_conta) REFERENCES plano_contas(id_conta)
);

INSERT INTO empresas (razao_social, nome_fantasia, cnpj)
VALUES ('Aliança Tecnologia & Gestão Ltda.', 'Aliança Contábil', '12.345.678/0001-90');

INSERT INTO plano_contas (id_empresa, codigo, nome, grupo, natureza) VALUES
(1, '1.1.01', 'Caixa', 'ATIVO_CIRCULANTE', 'D'),
(1, '1.1.02', 'Bancos Conta Movimento', 'ATIVO_CIRCULANTE', 'D'),
(1, '1.1.03', 'Contas a Receber', 'ATIVO_CIRCULANTE', 'D'),
(1, '1.1.04', 'Estoques de Mercadorias', 'ATIVO_CIRCULANTE', 'D'),
(1, '1.2.01', 'Veículos', 'ATIVO_NAO_CIRCULANTE', 'D'),
(1, '1.2.02', 'Máquinas e Equipamentos', 'ATIVO_NAO_CIRCULANTE', 'D'),
(1, '2.1.01', 'Fornecedores', 'PASSIVO_CIRCULANTE', 'C'),
(1, '2.1.02', 'Empréstimos e Financiamentos', 'PASSIVO_CIRCULANTE', 'C'),
(1, '2.1.03', 'Impostos a Pagar', 'PASSIVO_CIRCULANTE', 'C'),
(1, '3.1.01', 'Capital Social', 'PATRIMONIO_LIQUIDO', 'C'),
(1, '3.1.02', 'Lucros ou Prejuízos Acumulados', 'PATRIMONIO_LIQUIDO', 'C'),
(1, '4.1.01', 'Receita de Vendas', 'RECEITA', 'C'),
(1, '5.1.01', 'Custo das Mercadorias Vendidas (CMV)', 'DESPESA', 'D'),
(1, '5.1.02', 'Despesas Operacionais', 'DESPESA', 'D'),
(1, '5.1.03', 'Despesas Administrativas', 'DESPESA', 'D');
