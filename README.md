Projeto de Análise de Dados — Turma 05
1. Objetivo do projeto

O objetivo deste projeto é realizar a leitura, transformação, limpeza e análise exploratória de uma base de dados de varejo utilizando Python.

A análise foi realizada com o objetivo de compreender a estrutura dos dados, identificar possíveis problemas de qualidade e gerar informações estatísticas e agrupamentos que contribuam para a interpretação da base.

Foram utilizadas principalmente as bibliotecas CSV e Pandas para realizar o tratamento e a análise dos dados.

2. Base de dados

A base utilizada no projeto é a Base Varejo.csv, obtida a partir da base de varejo disponibilizada no Kaggle:

https://www.kaggle.com/datasets/namespaiva/base-varejo

O arquivo Base Varejo.csv deve estar na mesma pasta do arquivo analise.py para que o programa seja executado corretamente.

3. Importação dos dados

A leitura inicial da base foi realizada utilizando csv.DictReader, conforme solicitado no projeto.

import csv
import pandas as pd


with open("Base Varejo.csv", "r", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")
    dados = list(leitor)


df = pd.DataFrame(dados)

Após a leitura, os dados foram transformados em um DataFrame do Pandas para facilitar as etapas seguintes de tratamento e análise.

4. Transformação dos dados

Após a importação, foram realizadas transformações nos tipos de dados.

A coluna DATA foi convertida para o formato de data utilizando o módulo datetime por meio do Pandas:

df["DATA"] = pd.to_datetime(df["DATA"], dayfirst=True)

Também foram realizadas conversões das colunas numéricas para o tipo inteiro, quando necessário.

Exemplo:

df["CO_ID"] = df["CO_ID"].astype(int)
df["CL_ID"] = df["CL_ID"].astype(int)
df["CL_EC"] = df["CL_EC"].astype(int)
df["CL_FHL"] = df["CL_FHL"].astype(int)
df["PR_ID"] = df["PR_ID"].astype(int)

Essas transformações são importantes para garantir que cada variável seja armazenada no tipo adequado para as análises posteriores.