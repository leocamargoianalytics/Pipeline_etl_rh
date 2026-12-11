-- Active: 1794329744982@@127.0.0.1@3306@projects_rh
CREATE DATABASE IF NOT EXISTS projects_rh
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE projects_rh;

CREATE TABLE IF NOT EXISTS funcionarios (
    id_funcionario INT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    sobrenome VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    data_admissao DATE NOT NULL,
    cargo VARCHAR(30) NOT NULL,
    salario DECIMAL(10, 2) NOT NULL,
    id_departamento INT NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
ALTER TABLE funcionarios ADD COLUMN departamento VARCHAR(50) NOT NULL AFTER id_departamento;

-- Criando a tabela de Orçamento por Departamento
CREATE TABLE IF NOT EXISTS orcamento_departamentos (
    id_departamento INT PRIMARY KEY,
    departamento VARCHAR(50) NOT NULL,
    orcamento_mensal DECIMAL(10,2) NOT NULL,
    atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Agora vou inseri FP&A de Orçamento Aprovado (Bugted Mensal)

INSERT INTO orcamento_departamentos (id_departamento, departamento, orcamento_mensal) VALUES
(1, 'Financeiro', 30000.00), -- Realizado: 29.400,00 (Dentro!)
(2, ' Contábil', 30000.00), -- Realizado: 32.582,00 (Aqui estourou)
(3,  'Produção',       26000.00), -- Realizado: 25.300,00 (Dentro!)
(4,  'Administrativo', 32000.00), -- Realizado: 33.900,00 (Estourou!)
(5,  'Compras',        20000.00), -- Realizado: 18.500,00 (Dentro!)
(6,  'Logística',      25000.00), -- Realizado: 25.400,00 (Estourou!)
(7,  'Comercial',      28000.00), -- Realizado: 27.600,00 (Dentro!)
(8,  'Dados',          50000.00), -- Realizado: 56.100,00 (Estourou!)
(9,  'TI',             25000.00), -- Realizado: 23.600,00 (Dentro!)
(10, 'RH',             40000.00), -- Realizado: 41.500,00 (Estourou!)
(11, 'Marketing',      27000.00)  -- Realizado: 25.900,00 (Dentro!)
ON DUPLICATE KEY UPDATE
    departamento = VALUES(departamento),
    orcamento_mensal = VALUES(orcamento_mensal),
    atualizado_em = CURRENT_TIMESTAMP;

