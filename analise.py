import csv
import pandas as pd

# Importação da base de dados utilizando csv.DictReader
with open("Base Varejo.csv", "r", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")
    dados = list(leitor)
    df = pd.DataFrame(dados)

# Conversão da coluna DATA para o formato datetime
df["DATA"] = pd.to_datetime(df["DATA"], dayfirst=True)

# Conversão das colunas numéricas para o tipo inteiro
df["CO_ID"] = df["CO_ID"].astype(int)
df["CL_ID"] = df["CL_ID"].astype(int)
df["CL_EC"] = df["CL_EC"].astype(int)
df["CL_FHL"] = df["CL_FHL"].astype(int)
df["PR_ID"] = df["PR_ID"].astype(int)

# Remoção dos registros duplicados
df = df.drop_duplicates()

# Tratamento das categorias de produto vazias
if df["PR_CAT"].isnull().any():
    df["PR_CAT"] = df["PR_CAT"].fillna("Sem Categoria")
else:
    print("Não há categorias vazias.")

# Agrupamento por gênero e estado civil
print(df.groupby(["CL_GENERO", "CL_EC"]).size())

# Agrupamento por categoria de produto e segmento
print(df.groupby(["PR_CAT", "CL_SEG"]).size())

# Estatísticas descritivas do número de filhos dos clientes
print("Média:", round(df["CL_FHL"].mean(), 2))
print("Mínimo:", df["CL_FHL"].min())
print("Máximo:", df["CL_FHL"].max())
print("Quantidade:", df["CL_ID"].count())
print("Mediana:", df["CL_FHL"].median())
print("Soma:", df["CL_FHL"].sum())

# Exportação da base tratada para um novo arquivo CSV
df.to_csv("df_limpo.csv", index=False)