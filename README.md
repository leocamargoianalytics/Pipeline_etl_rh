# 📊 Pipeline ETL & Análise de RH / FP&A (Python + MySQL)

Projeto prático de Engenharia e Análise de Dados que simula um fluxo completo (**End-to-End**): geração de dados sintéticos de Recursos Humanos, pipeline de extração, tratamento e carga (**ETL**) em **Python** para um banco relacional **MySQL**, e consultas analíticas em **SQL** voltadas para **FP&A e People Analytics**.

---

## 🏗️ Arquitetura do Projeto

```text
projects_rh/
├── data/
│   └── funcionarios_rh.xlsx     # Base de origem gerada (50 colaboradores)
├── sql/
│   ├── ddl_projects_rh.sql      # DDL: Criação do banco, tabela e chaves
│   └── analises-rh.sql          # DQL: 4 consultas analíticas de negócio
├── gerar_planilha_rh.py         # Script gerador da base Excel sintética
├── pipeline_etl.py              # Pipeline ETL (Extract, Transform, Load)
├── requirements.txt             # Dependências Python do projeto
├── .env                         # Credenciais locais (ignorado pelo Git)
└── .gitignore                   # Proteção de arquivos sensíveis
```
## 🛠️ Tecnologias Utilizadas

* ** Python3 (Pandas, OpenPyXL, MySQL Connector, Python-Dotenv)
* ** Banco de Dados: ** MySQL 8
* ** Linguagem de Consultas: ** SQL (DDL e DQL)
* ** Versionamento & IDE: ** Git, Github e VS Code

---
## 📈 Principais Análises SQL Desenvolvidas

1. ** Folha Salarial e Headcount por departamento:
** Visão de centros de Custos ('SUM', 'COUNT','AVG','GROUPBY')

2. ** Amplitude Dalarial por cargo:
** Piso, média de teto remuneratório ('MIN','AVG','MAX')

3. Evolução histórica de Contratações:
** Análise de dafra por ano de adminissão ('YEAR','ORDER BY ASC')

4. Top 10 Maiores salários 
** Ranking executivo de auditoria ('CONCAT','ORDER BY DESC','LIMIT')

## 🚀 Como Executar Localmente

1. Clone o repositório e instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Crie um arquivo `.env` na raiz com suas credenciais MySQL (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`).
3. Execute o script `sql/ddl_projects_rh.sql` no MySQL para criar a estrutura do banco.
4. Rode o pipeline de carga:
   ```bash
   python pipeline_etl.py
   ```
5. Execute as queries do arquivo `sql/analises-rh.sql`.