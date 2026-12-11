import os
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# 1. Carrega as variáveis secretas do arquivo .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# 2. Monta a string de conexão segura e cria o motor do SQLAlchemy
url_conexao = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(url_conexao)

# 3. EXTRACT: Lê a planilha Excel do RH
caminho_excel = Path("data") / "funcionarios_rh.xlsx"

if not caminho_excel.exists():
    raise FileNotFoundError(f"Arquivo não encontrado em: {caminho_excel}")

df = pd.read_excel(caminho_excel)
print(f"Extração concluída: {len(df)} registros lidos da planilha.")

colunas_texto = ["nome", "sobrenome","email","cargo", "departamento"]
for col in colunas_texto:
    df[col] = df[col].astype(str).str.strip()
df["email"] = df["email"].str.lower()
df["data_admissao"] = pd.to_datetime(df["data_admissao"]).dt.date
df["salario"] = pd.to_numeric(df["salario"]).round(2)
print("Transformação (Data Quality) concluída com sucesso.")

# Criei dois contadores zerados na memoria, cada funcionário que passar pelo loop, vai somar +1 
inseridos = 0
atualizados = 0

query_upsert = text("""
                INSERT INTO funcionarios (
                    id_funcionario, nome, sobrenome, email, data_admissao, cargo, salario, id_departamento, departamento
                ) VALUES (
                    :id_funcionario, :nome, :sobrenome, :email, :data_admissao, :cargo, :salario, :id_departamento, :departamento
                )
                ON DUPLICATE KEY UPDATE
                nome = VALUES(nome),
                sobrenome = VALUES(sobrenome),
                email = VALUES(email),
                data_admissao = VALUES(data_admissao),
                cargo = VALUES(cargo),
                salario = VALUES(salario),
                id_departamento = VALUES(id_departamento),
                departamento = VALUES(departamento);                
""")
with engine.begin() as conn:
    for registro in df.to_dict(orient="records"):
        resultado = conn.execute(query_upsert, registro)
        if resultado.rowcount == 1:
            inseridos += 1
        elif resultado.rowcount == 2:
            atualizados += 1
print(f"ETL concluído: Inseridos: {inseridos}, Atualizados: {atualizados}")

qtd_origem = len(df)
soma_origem = round(df["salario"].sum(),2)
query_conciliacao = text("""
    SELECT COUNT(*), SUM(salario) FROM funcionarios;
""")
with engine.connect() as conn:
        qtd_destino, soma_destino = conn.execute(query_conciliacao).fetchone()
        soma_destino = round(float(soma_destino),2)
if qtd_origem == qtd_destino and soma_origem == soma_destino:
    print(f"CONCILIAÇÃO APROVADA! Registros: {qtd_destino} | Folha Total: R$ {soma_destino:,.2f}")
else:
    raise ValueError(
        f"ALERTA DE DIVERGÊNCIA! Origem: ({qtd_origem}, R$ {soma_origem}) "
        f"!= Destino: ({qtd_destino}, R$ {soma_destino})"
    )
    
