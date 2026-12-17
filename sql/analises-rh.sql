USE projects_rh;
SELECT
    id_departamento,
    departamento,
    COUNT(id_funcionario) AS total_funcionarios,
    ROUND(SUM(salario),2) AS folha_salarial_total,
    ROUND(AVG(salario),2) AS media_salarial
FROM funcionarios
GROUP BY id_departamento, departamento
ORDER BY folha_salarial_total DESC;

SELECT
    cargo,
    count(*) AS qtd_colaboradores,
    MIN(salario) AS menor_salario,
    ROUND(AVG(salario),2) AS salario_medio,
    MAX(salario) AS maior_salario
FROM funcionarios
GROUP BY cargo
ORDER BY salario_medio DESC;

SELECT
    YEAR(data_admissao) AS ano_admissao,
    COUNT(*) AS novas_contratacoes,
    ROUND(SUM(salario),2) AS impacto_folha_anual
FROM funcionarios
GROUP BY YEAR(data_admissao)
ORDER BY ano_admissao ASC;

SELECT
    id_funcionario,
    CONCAT(nome, ' ', sobrenome) AS nome_completo,
    cargo,
    departamento,
    salario,
    data_admissao
FROM funcionarios
ORDER BY salario DESC
LIMIT 10;

SELECT
    nome,
    sobrenome,
    cargo,
    salario,
    departamento
FROM funcionarios
WHERE salario > 10000
ORDER BY nome ASC;

-- Trazenda a Análise Executiva de FP&A de Orçado vs Realizado por Departamento
SELECT
    f.id_departamento,
    f.departamento,
    COUNT(f.id_funcionario) AS headcount,
    o.orcamento_mensal AS orcado,
    ROUND(SUM(f.salario),2) AS realizado,
    ROUND(o.orcamento_mensal - SUM(f.salario),2) AS saldo_orcamento,
    CASE
        WHEN SUM(f.salario) > o.orcamento_mensal THEN 'Estouro de Orçamento'
        ELSE 'Dentro do Orçamento'
        END AS status_orcamento
FROM funcionarios f
LEFT JOIN orcamento_departamentos o

    ON f.id_departamento = o.id_departamento
GROUP BY f.id_departamento, f.departamento, o.orcamento_mensal
ORDER BY saldo_orcamento ASC;

SELECT * FROM vw_orcado_realizado_rh
ORDER BY saldo_orcamento ASC;

-- Consulta 4 (Missão 4): Ranking de Estouro e Participação (%) na Folha com Window Functions
SELECT
    RANK() OVER (ORDER BY saldo_orcamento ASC) AS ranking_atencao,
    departamento,
    folha_realizada,
    orcamento_aprovado,
    saldo_orcamento,
    ROUND((folha_realizada / SUM(folha_realizada) OVER ()) * 100, 2) AS pct_folha_total,
    status_orcamento
FROM vw_orcado_realizado_rh
ORDER BY ranking_atencao ASC;

-- Consulta 5 (Missão 4): Ranking Particionado por Status (PARTITION BY)
SELECT
    status_orcamento,
    RANK() OVER (PARTITION BY status_orcamento ORDER BY saldo_orcamento ASC) AS ranking_no_grupo,
    departamento,
    folha_realizada,
    orcamento_aprovado,
    saldo_orcamento
FROM vw_orcado_realizado_rh
ORDER BY status_orcamento DESC, ranking_no_grupo ASC;

DESCRIBE funcionarios;
DESCRIBE orcamento_departamentos;
SELECT 
    o.id_departamento,
    o.departamento,
    o.orcamento_mensal,
    COALESCE(SUM(f.salario), 0) AS realizado_mensal
FROM orcamento_departamentos o
LEFT JOIN funcionarios f ON o.id_departamento = f.id_departamento
GROUP BY o.id_departamento, o.departamento, o.orcamento_mensal

UNION
SELECT
    f.id_departamento,
    f.departamento,
    COALESCE(o.orcamento_mensal, 0) AS orcamento_mensal,
    SUM(f.salario) AS realizado_mensal
FROM orcamento_departamentos o
RIGHT JOIN funcionarios f ON o.id_departamento = f.id_departamento
GROUP BY f.id_departamento, f.departamento, o.orcamento_mensal;

UPDATE orcamento_departamentos
SET departamento = TRIM(departamento)
WHERE id_departamento = 2;

ALTER TABLE funcionarios
ADD CONSTRAINT fk_func_departamento
FOREIGN KEY (id_departamento) REFERENCES orcamento_departamentos(id_departamento);
