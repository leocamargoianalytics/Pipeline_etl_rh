# 📊 Pipeline ETL & Dashboard Executivo de FP&A — Orçado vs. Realizado (RH)

![Dashboard Executivo de FP&A](assets/dashboard_preview.png)

## 🎯 Problema de Negócio (Contexto FP&A & Controladoria)
Em rotinas de Planejamento Financeiro (FP&A) e Recursos Humanos, os dados da **folha salarial realizada** costumam ficar isolados dos **limites de orçamento aprovados** por centro de custo. Quando esse cruzamento depende de planilhas manuais e `PROCV`, aumentam os riscos de fórmulas quebradas, retrabalho no fechamento mensal e atraso na identificação de desvios.

Este projeto implementa uma solução **End-to-End (Ponta a Ponta)** que automatiza a extração e tratamento dos dados via **Python**, estrutura a modelagem relacional e regras de negócio no **MySQL** e entrega os indicadores prontos para tomada de decisão executiva no **Power BI**.

---

## 🏗️ Arquitetura da Solução

```text
[Dados Brutos RH] ──▶ [Python / Pandas (ETL Idempotente)] ──▶ [MySQL (Modelagem + Camada Semântica VIEW)] ──▶ [Power BI (Dashboard Executivo)]
```

### 1. Extração, Tratamento e Carga (`src/`)
* **Python & Pandas:** Padronização de tipos, limpeza de registros e tratamento de regras de negócio antes da carga.
* **Carga Idempotente (`ON DUPLICATE KEY UPDATE`):** Garante que reexecuções do pipeline atualizem registros existentes sem gerar duplicidade no banco de dados.

### 2. Engenharia SQL, Modelagem & Camada Semântica (`sql/`)
* **Modelagem Relacional (`ddl_projects_rh.sql`):** Separação entre fatos realizados (`funcionarios`) e metas aprovadas por departamento (`orcamento_departamentos`), ligados via chave estrangeira (`id_departamento`).
* **Cruzamento e Farol de Gestão (`LEFT JOIN` + `CASE WHEN`):** Cálculo automático do saldo orçamentário e classificação executiva (`Estouro de Orçamento` vs. `Dentro do Orçamento`).
* **Camada Semântica (`CREATE OR REPLACE VIEW vw_orcado_realizado_rh`):** Entrega os indicadores consolidados diretamente para o Power BI, evitando duplicação de regras de negócio no front-end.
* **Análises Avançadas (`analises-rh.sql`):** Uso de **Window Functions** (`RANK()`, `OVER()`, `PARTITION BY`) para ranqueamento de desvios e cálculo de representatividade (`%`) de cada área na folha global.

### 3. Visualização Executiva (`powerbi/`)
* **Conexão Direta com MySQL:** Consumo otimizado da view `vw_orcado_realizado_rh`.
* **KPIs e Diagnóstico Visual:**
  * **Folha Realizada Total:** `R$ 339,78 Mil` vs. **Orçamento Aprovado:** `R$ 333,00 Mil` (**Déficit Geral:** `-R$ 6,78 Mil`).
  * **Análise de Desvios por Área:** Identificação imediata dos 5 departamentos com estouro orçamentário (liderados por **Dados**, com `-R$ 6,10 Mil` e `16,51%` de participação na folha total).

---

## 📂 Estrutura do Repositório

```text
Pipeline_etl_rh/
├── assets/          # Prints do dashboard e evidências da conexão SQL -> Power BI
├── data/            # Bases de dados utilizadas no pipeline
├── powerbi/         # Arquivo do dashboard interativo (.pbix)
├── sql/             # Scripts DDL (tabelas e views) e consultas analíticas (DQL)
├── src/             # Scripts Python de extração, transformação e carga (ETL)
└── README.md        # Documentação executiva e técnica do projeto
```

---

## 🛠️ Stack Tecnológica
* **Linguagem & ETL:** Python, Pandas, SQLAlchemy / PyMySQL
* **Banco de Dados:** MySQL (Modelagem Relacional, Views, Window Functions)
* **Business Intelligence:** Power BI Desktop
* **Versionamento:** Git & GitHub
