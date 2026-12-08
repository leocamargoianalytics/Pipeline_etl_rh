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
