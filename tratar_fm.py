# import pandas as pd
# import glob
# from datetime import datetime
# from pathlib import Path

# arquivos = Path(r"C:\\Users\\igor.amor\\Documents\\Coletas de Bases").glob("*.xlsx")

# dfs = []

# for arq in arquivos:
#     df = pd.read_excel(arq)
#     dfs.append(df)

# df_unico = pd.concat(dfs, ignore_index=True)

# df_unico = df_unico[~df_unico["Número de pedido JMS"].astype(str).str.contains("-", na=False)]
# df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.contains("MOOCA", na=False)]
# df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.startswith("PA ", na=False)]
# df_unico = df_unico[~df_unico["Digitalizador"].astype(str).str.startswith("DF ", na=False)]
# df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.startswith("F ", na=False)]
# df_unico = df_unico[~df_unico["Digitalizador"].astype(str).str.startswith("BASE", na=False)]

# hoje = datetime.today().strftime("%d-%m-%Y")

# nome_arquivo = f"FM_{hoje}.xlsx"

# df_unico.to_excel(f"{nome_arquivo}.xlsx")


import pandas as pd
from datetime import datetime
from pathlib import Path

print("🔍 Buscando arquivos Excel na pasta...")

arquivos = list(Path(r"C:\Users\igor.amor\Documents\Coletas de Bases").glob("*.xlsx"))

print(f"📁 {len(arquivos)} arquivos encontrados.")

if len(arquivos) == 0:
    print("⚠ Nenhum arquivo encontrado. Verifique o caminho da pasta.")
    exit()

dfs = []

for i, arq in enumerate(arquivos, start=1):
    print(f"📄 Lendo arquivo {i}/{len(arquivos)}: {arq.name}")

    df = pd.read_excel(arq)
    dfs.append(df)

print("🔗 Unindo todos os arquivos em um único DataFrame...")

df_unico = pd.concat(dfs, ignore_index=True)

print("🧹 Aplicando filtros de limpeza de dados...")

df_unico = df_unico[~df_unico["Número de pedido JMS"].astype(str).str.contains("-", na=False)]
df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.contains("MOOCA", na=False)]
df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.startswith("PA ", na=False)]
df_unico = df_unico[~df_unico["Digitalizador"].astype(str).str.startswith("DF ", na=False)]
df_unico = df_unico[~df_unico["Base de escaneamento"].astype(str).str.startswith("F ", na=False)]
df_unico = df_unico[~df_unico["Digitalizador"].astype(str).str.startswith("BASE", na=False)]

print("📅 Gerando nome do arquivo com a data de hoje...")

hoje = datetime.today().strftime("%d-%m-%Y")
nome_arquivo = f"FM_{hoje}.xlsx"

print(f"💾 Salvando arquivo final: {nome_arquivo}")

df_unico.to_excel(nome_arquivo, index=False)

print("✅ Arquivo salvo com sucesso!")
print("🏁 Automação finalizada.")