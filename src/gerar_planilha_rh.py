import pandas as pd
from pathlib import Path

caminho_arquivo = Path("data") / "funcionarios_rh.xlsx"

dados_funcionarios =[    
    # --- 1. FINANCEIRO (id_departamento: 1) ---
    {"id_funcionario": 101, "nome": "  Mariana ", "sobrenome": "Costa", "email": "MARIANA.COSTA@GMAIL.COM", "data_admissao": "2023-05-10", "cargo": "Analista Financeiro Júnior", "salario": 3400.00, "id_departamento": 1, "departamento": "Financeiro"},
    {"id_funcionario": 102, "nome": "Ricardo", "sobrenome": "Almeida", "email": "ricardo.almeida@gmail.com", "data_admissao": "2021-08-14", "cargo": "Analista Financeiro Pleno", "salario": 5600.00, "id_departamento": 1, "departamento": "Financeiro"},
    {"id_funcionario": 103, "nome": "Patrícia", "sobrenome": "Nogueira", "email": "patricia.nogueira@gmail.com", "data_admissao": "2019-11-03", "cargo": "Analista Financeiro Sênior", "salario": 8400.00, "id_departamento": 1, "departamento": "Financeiro"},
    {"id_funcionario": 104, "nome": "Roberto", "sobrenome": "Vasconcelos", "email": "roberto.vasconcelos@gmail.com", "data_admissao": "2018-02-20", "cargo": "Supervisor Financeiro", "salario": 11200.00, "id_departamento": 1, "departamento": "Financeiro"},

    # --- 2. CONTÁBIL (id_departamento: 2) ---
    {"id_funcionario": 200, "nome": "Ana Luisa", "sobrenome": "Lustosa", "email": "ana.l.lustosa@gmail.com", "data_admissao": "2020-01-12", "cargo": "Analista de Controladoria", "salario": 4982.00, "id_departamento": 2, "departamento": "Contábil"},
    {"id_funcionario": 201, "nome": "Camila", "sobrenome": "Ferreira", "email": "camila.ferreira@gmail.com", "data_admissao": "2024-01-15", "cargo": "Analista Contábil Júnior", "salario": 3300.00, "id_departamento": 2, "departamento": "Contábil"},
    {"id_funcionario": 202, "nome": "Thiago", "sobrenome": "Mendonça", "email": "Thiago.Mendonca@gmail.com", "data_admissao": "2022-06-01", "cargo": "Analista Contábil Pleno", "salario": 5400.00, "id_departamento": 2, "departamento": "Contábil"},
    {"id_funcionario": 203, "nome": "Beatriz", "sobrenome": "Siqueira", "email": "beatriz.siqueira@gmail.com", "data_admissao": "2020-04-12", "cargo": "Analista Contábil Sênior", "salario": 8100.00, "id_departamento": 2, "departamento": "Contábil"},
    {"id_funcionario": 204, "nome": "Sérgio", "sobrenome": "Monteiro", "email": "sergio.monteiro@gmail.com", "data_admissao": "2017-09-18", "cargo": "Supervisor Contábil", "salario": 10800.00, "id_departamento": 2, "departamento": "Contábil"},

    # --- 3. PRODUÇÃO (id_departamento: 3) ---
    {"id_funcionario": 301, "nome": "Lucas", "sobrenome": "Ribeiro", "email": "lucas.ribeiro@gmail.com", "data_admissao": "2023-09-04", "cargo": "Analista de Produção Júnior", "salario": 3100.00, "id_departamento": 3, "departamento": "Produção"},
    {"id_funcionario": 302, "nome": "Fernanda", "sobrenome": "Gomes", "email": "fernanda.gomes@gmail.com", "data_admissao": "2021-03-22", "cargo": "Analista de Produção Pleno", "salario": 4900.00, "id_departamento": 3, "departamento": "Produção"},
    {"id_funcionario": 303, "nome": "André", "sobrenome": "Cardoso", "email": "andre.cardoso@gmail.com", "data_admissao": "2019-07-11", "cargo": "Analista de Produção Sênior", "salario": 7500.00, "id_departamento": 3, "departamento": "Produção"},
    {"id_funcionario": 304, "nome": "Cláudio", "sobrenome": "Barros", "email": "claudio.barros@gmail.com", "data_admissao": "2016-10-05", "cargo": "Supervisor de Produção", "salario": 9800.00, "id_departamento": 3, "departamento": "Produção"},

    # --- 4. ADMINISTRATIVO (id_departamento: 4) ---
    {"id_funcionario": 400, "nome": "Anderson", "sobrenome": "Pereira", "email": "anderson.pereira@gmail.com", "data_admissao": "2021-09-24", "cargo": "Porteiro", "salario": 2500.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 401, "nome": "Baltazar", "sobrenome": "da Cruz", "email": "baltazar.da.cruz@gmail.com", "data_admissao": "2021-12-23", "cargo": "Segurança Patrimonial", "salario": 3800.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 402, "nome": "Juliana", "sobrenome": "Martins", "email": "juliana.martins@gmail.com", "data_admissao": "2024-03-01", "cargo": "Analista Administrativo Júnior", "salario": 2900.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 403, "nome": "Rafael", "sobrenome": " Teixeira ", "email": "rafael.teixeira@gmail.com", "data_admissao": "2022-02-14", "cargo": "Analista Administrativo Pleno", "salario": 4500.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 404, "nome": "Vanessa", "sobrenome": "Campos", "email": "vanessa.campos@gmail.com", "data_admissao": "2020-08-19", "cargo": "Analista Administrativo Sênior", "salario": 6800.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 405, "nome": "Eduardo", "sobrenome": "Pacheco", "email": "eduardo.pacheco@gmail.com", "data_admissao": "2018-05-07", "cargo": "Supervisor Administrativo", "salario": 9200.00, "id_departamento": 4, "departamento": "Administrativo"},
    {"id_funcionario": 406, "nome": "Marcos", "sobrenome": "Valério", "email": "marcos.valerio@gmail.com", "data_admissao": "2022-04-01", "cargo": "Assessor de Imprensa", "salario": 4200.00, "id_departamento": 4, "departamento": "Administrativo"},

    # --- 5. COMPRAS (id_departamento: 5) ---
    {"id_funcionario": 501, "nome": "Larissa", "sobrenome": "Duarte", "email": "larissa.duarte@gmail.com", "data_admissao": "2023-10-16", "cargo": "Analista de Compras Júnior", "salario": 3200.00, "id_departamento": 5, "departamento": "Compras"},
    {"id_funcionario": 502, "nome": "Gustavo", "sobrenome": "Rocha", "email": "gustavo.rocha@gmail.com", "data_admissao": "2021-11-08", "cargo": "Analista de Compras Pleno", "salario": 5100.00, "id_departamento": 5, "departamento": "Compras"},
    {"id_funcionario": 503, "nome": "Marcelo", "sobrenome": "Azevedo", "email": "marcelo.azevedo@gmail.com", "data_admissao": "2017-12-01", "cargo": "Supervisor de Compras", "salario": 10200.00, "id_departamento": 5, "departamento": "Compras"},

    # --- 6. LOGÍSTICA (id_departamento: 6) ---
    {"id_funcionario": 601, "nome": "Bruno", "sobrenome": "Nascimento", "email": "bruno.nascimento@gmail.com", "data_admissao": "2024-04-08", "cargo": "Analista de Logística Júnior", "salario": 3150.00, "id_departamento": 6, "departamento": "Logística"},
    {"id_funcionario": 602, "nome": "Tatiane", "sobrenome": "Moura", "email": "tatiane.moura@gmail.com", "data_admissao": "2022-07-19", "cargo": "Analista de Logística Pleno", "salario": 4950.00, "id_departamento": 6, "departamento": "Logística"},
    {"id_funcionario": 603, "nome": "Diego", "sobrenome": "Cavalcanti", "email": "diego.cavalcanti@gmail.com", "data_admissao": "2020-02-10", "cargo": "Analista de Logística Sênior", "salario": 7400.00, "id_departamento": 6, "departamento": "Logística"},
    {"id_funcionario": 604, "nome": "Fábio", "sobrenome": " Rezende", "email": "fabio.rezende@gmail.com", "data_admissao": "2018-09-03", "cargo": "Supervisor de Logística", "salario": 9900.00, "id_departamento": 6, "departamento": "Logística"},

    # --- 7. COMERCIAL (id_departamento: 7) ---
    {"id_funcionario": 701, "nome": "Aline", "sobrenome": "Vieira", "email": "aline.vieira@gmail.com", "data_admissao": "2023-08-21", "cargo": "Analista Comercial Júnior", "salario": 3300.00, "id_departamento": 7, "departamento": "Comercial"},
    {"id_funcionario": 702, "nome": "Rodrigo", "sobrenome": "Borges", "email": "rodrigo.borges@gmail.com", "data_admissao": "2021-05-17", "cargo": "Analista Comercial Pleno", "salario": 5300.00, "id_departamento": 7, "departamento": "Comercial"},
    {"id_funcionario": 703, "nome": "Cristina", "sobrenome": "Santana", "email": "cristina.santana@gmail.com", "data_admissao": "2019-01-28", "cargo": "Analista Comercial Sênior", "salario": 8000.00, "id_departamento": 7, "departamento": "Comercial"},
    {"id_funcionario": 704, "nome": "Alexandre", "sobrenome": "Farias", "email": "alexandre.farias@gmail.com", "data_admissao": "2017-06-12", "cargo": "Supervisor Comercial", "salario": 11000.00, "id_departamento": 7, "departamento": "Comercial"},

    # --- 8. DADOS (id_departamento: 8) ---
    {"id_funcionario": 801, "nome": "José Leonardo", "sobrenome": "Camargo", "email": "jose.leonardo@gmail.com", "data_admissao": "2023-11-28", "cargo": "Engenheiro de Dados Sênior", "salario": 11500.00, "id_departamento": 8, "departamento": "Dados"},
    {"id_funcionario": 802, "nome": "Isabela", "sobrenome": "Marcondes", "email": "isabela.marcondes@gmail.com", "data_admissao": "2024-02-15", "cargo": "Analista de Dados Júnior", "salario": 3500.00, "id_departamento": 8, "departamento": "Dados"},
    {"id_funcionario": 803, "nome": "Gabriela", "sobrenome": "Cristaldo", "email": "gabriela.cristaldo@gmail.com", "data_admissao": "2023-12-04", "cargo": "Analista de Dados Júnior", "salario": 3800.00, "id_departamento": 8, "departamento": "Dados"},
    {"id_funcionario": 804, "nome": "Vinícius", "sobrenome": "Laitner Machado", "email": "vinicius.laitner@gmail.com", "data_admissao": "2022-01-10", "cargo": "Analista de Dados Pleno", "salario": 6500.00, "id_departamento": 8, "departamento": "Dados"},
    {"id_funcionario": 805, "nome": "Henrique", "sobrenome": "Macedo", "email": "henrique.macedo@gmail.com", "data_admissao": "2020-09-14", "cargo": "Analista de Dados Sênior", "salario": 9800.00, "id_departamento": 8, "departamento": "Dados"},
    {"id_funcionario": 806, "nome": "Daniela", "sobrenome": " Tavares", "email": "DANIELA.TAVARES@GMAIL.COM", "data_admissao": "2018-11-19", "cargo": "Supervisora de Dados", "salario": 13500.00, "id_departamento": 8, "departamento": "Dados"},
    
    # --- 9. TI (id_departamento: 9) ---
    {"id_funcionario": 900, "nome": "Felipe", "sobrenome": "Laitner", "email": "felipe.laitner@gmail.com", "data_admissao": "2020-03-19", "cargo": "Gestor de TI", "salario": 13800.00, "id_departamento": 9, "departamento": "TI"},
    {"id_funcionario": 901, "nome": "Matheus", "sobrenome": "Lopes", "email": "matheus.lopes@gmail.com", "data_admissao": "2024-02-05", "cargo": "Analista de TI Júnior", "salario": 3600.00, "id_departamento": 9, "departamento": "TI"},
    {"id_funcionario": 902, "nome": "Carla", "sobrenome": "Dias", "email": "carla.dias@gmail.com", "data_admissao": "2021-10-25", "cargo": "Analista de TI Sênior", "salario": 6200.00, "id_departamento": 9, "departamento": "TI"},

    # --- 10. RH (id_departamento: 10) ---
    {"id_funcionario": 1001, "nome": "Juliana", "sobrenome": "Alves", "email": "juliana.alves@gmail.com", "data_admissao": "2020-01-15", "cargo": "Analista de RH Júnior", "salario": 3500.00, "id_departamento": 10, "departamento": "RH"},
    {"id_funcionario": 1002, "nome": "Bruno", "sobrenome": "Silva", "email": "bruno.silva@gmail.com", "data_admissao": "2021-05-20", "cargo": "Analista de RH Pleno", "salario": 6500.00, "id_departamento": 10, "departamento": "RH"},
    {"id_funcionario": 1003, "nome": "Carla", "sobrenome": "Souza", "email": "carla.souza@gmail.com", "data_admissao": "2022-08-12", "cargo": "Analista de RH Sênior", "salario": 9500.00, "id_departamento": 10, "departamento": "RH"},
    {"id_funcionario": 1004, "nome": "Ricardo", "sobrenome": "Mendes", "email": "ricardo.mendes@gmail.com", "data_admissao": "2020-11-30", "cargo": "Analista de RH Sênior", "salario": 9500.00, "id_departamento": 10, "departamento": "RH"},
    {"id_funcionario": 1005, "nome": "Marjore", "sobrenome": "Montevelle", "email": "marjore.montevelle@gmail.com", "data_admissao": "2020-12-30", "cargo": "Gerente de RH", "salario": 12500.00, "id_departamento": 10, "departamento": "RH"},
    
    # -- 11. MARKETING (id_departamento: 11) ---
    {"id_funcionario": 1100, "nome": "Ana Helena", "sobrenome": "de Souza", "email": "ana.h.souza@gmail.com", "data_admissao": "2023-03-15", "cargo": "Analista de Marketing Sênior", "salario": 7200.00, "id_departamento": 11, "departamento": "Marketing"},
    {"id_funcionario": 1101, "nome": "Bruno", "sobrenome": "Lima", "email": "bruno.lima@gmail.com", "data_admissao": "2023-04-20", "cargo": "Analista de Marketing Júnior", "salario": 3500.00, "id_departamento": 11, "departamento": "Marketing"},
    {"id_funcionario": 1102, "nome": "Catarina", "sobrenome": "Amancio", "email": "catarina.amancio@gmail.com", "data_admissao": "2023-05-10", "cargo": "Analista de Marketing Pleno", "salario": 5500.00, "id_departamento": 11, "departamento": "Marketing"},
    {"id_funcionario": 1103, "nome": "Marcelle", "sobrenome": "Shuwartzer", "email": "marcelle.shuwartzer@gmail.com", "data_admissao": "2023-06-15", "cargo": "Supervisor de Marketing", "salario": 9700.00, "id_departamento": 11, "departamento": "Marketing"}
]
df = pd.DataFrame(dados_funcionarios)
caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
df.to_excel(caminho_arquivo, index=False)
print(f"Planilha gerada com sucesso em: {caminho_arquivo} ({len(df)} funcionários)")
