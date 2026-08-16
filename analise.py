import csv
import pandas as pd
with open("Base Varejo.csv", "r", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")
    dados = list(leitor)
    df = pd.DataFrame(dados)

df["DATA"] = pd.to_datetime(df["DATA"], dayfirst=True)
df["CO_ID"] = df["CO_ID"].astype(int)
df["CL_ID"] = df["CL_ID"].astype(int)
df["CL_EC"] = df["CL_EC"].astype(int)
df["CL_FHL"] = df["CL_FHL"].astype(int)
df["PR_ID"] = df["PR_ID"].astype(int)


df = df.drop_duplicates()
if df["PR_CAT"].isnull().any():
    df["PR_CAT"] = df["PR_CAT"].fillna("Sem Categoria")
else:
    print("Não há categorias vazias.")


print(df.groupby(["CL_GENERO", "CL_EC"]).size())
print(df.groupby(["PR_CAT", "CL_SEG"]).size())
print(round(df["CL_FHL"].mean(), 2))
print(df["CL_FHL"].min())
print(df["CL_FHL"].max())
print(df["CL_ID"].count())
print(df["CL_FHL"].median())
print(df["CL_FHL"].sum())
df.to_csv("df_limpo.csv", index=False)
