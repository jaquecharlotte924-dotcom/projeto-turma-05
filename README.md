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
5. Limpeza dos dados

A etapa de limpeza foi realizada antes da geração das estatísticas e dos agrupamentos.

Foram realizadas as seguintes etapas:

verificação dos tipos de dados;
identificação de valores nulos;
tratamento de categorias vazias;
remoção de registros duplicados;
conversão de datas;
conversão de colunas numéricas;
criação do arquivo final df_limpo.csv.
Tratamento da categoria de produto

Foi utilizada uma condição if/else para verificar a existência de valores vazios na categoria de produto.

if df["PR_CAT"].isnull().any():
    df["PR_CAT"] = df["PR_CAT"].fillna("Sem Categoria")
else:
    print("Não há categorias vazias.")

Os valores ausentes encontrados nessa categoria foram tratados como "Sem Categoria", evitando que informações vazias prejudicassem os agrupamentos posteriores.

Remoção de duplicidades

Também foram removidos registros duplicados da base.

Após a remoção dos registros duplicados, a base ficou com 733.447 registros.

A limpeza dos dados é importante porque informações duplicadas, valores ausentes e tipos de dados incorretos podem prejudicar os resultados da análise.

6. Geração de estatísticas

Foi realizada uma análise estatística da coluna CL_FHL, referente ao número de filhos dos clientes.

Foram calculados:

média;
mínimo;
máximo;
quantidade de registros;
mediana;
soma.

Exemplo:

print(round(df["CL_FHL"].mean(), 2))
print(df["CL_FHL"].min())
print(df["CL_FHL"].max())
print(df["CL_FHL"].count())
print(df["CL_FHL"].median())
print(df["CL_FHL"].sum())

Essas estatísticas permitem compreender melhor a distribuição do número de filhos entre os clientes presentes na base.

7. Agrupamentos e análise dos dados

Foram realizados agrupamentos para identificar padrões e relações entre diferentes características dos clientes e dos produtos.

7.1 Gênero e estado civil

Foi realizado um agrupamento utilizando as variáveis CL_GENERO e CL_EC:

df.groupby(["CL_GENERO", "CL_EC"]).size()

Esse agrupamento permite observar a quantidade de registros de acordo com as combinações entre gênero e estado civil.

7.2 Categoria de produto e segmento

Também foi realizado um agrupamento utilizando PR_CAT e CL_SEG:

df.groupby(["PR_CAT", "CL_SEG"]).size()

Esse agrupamento permite observar como as categorias de produtos estão distribuídas entre os diferentes segmentos.
8. Resultados e insights

A análise exploratória permitiu identificar alguns pontos importantes sobre a base de dados.

Qualidade dos dados

A etapa de limpeza foi necessária para garantir maior confiabilidade dos resultados. A remoção de registros duplicados reduziu a possibilidade de que determinados registros fossem contabilizados mais de uma vez.

Número de filhos dos clientes

A análise estatística da variável CL_FHL permitiu identificar medidas como média, mínimo, máximo, mediana e soma, possibilitando compreender melhor o perfil dos clientes em relação ao número de filhos.

Agrupamentos

Os agrupamentos realizados possibilitaram observar padrões entre:

gênero e estado civil;
categoria de produto e segmento.

Essas combinações ajudam a compreender melhor a distribuição dos registros e podem auxiliar em análises futuras relacionadas ao comportamento dos clientes e dos produtos.

9. ETL e qualidade dos dados

O projeto também apresenta um processo semelhante ao conceito de ETL — Extract, Transform and Load.

Extract — Extração

A primeira etapa consiste na leitura da base Base Varejo.csv utilizando csv.DictReader.

Transform — Transformação

Na segunda etapa foram realizadas transformações e tratamentos, como:

conversão de tipos;
conversão da coluna de data;
tratamento de valores nulos;
remoção de duplicidades;
organização das informações.
Load — Carregamento

Após o tratamento, os dados foram utilizados nas análises e também foi gerado o arquivo:

df_limpo.csv

A utilização desse processo contribui para melhorar a qualidade e a confiabilidade dos dados utilizados na análise.

10. Arquivos do projeto

O repositório contém os seguintes arquivos principais:

.gitattributes
Base Varejo.csv
df_limpo.csv
analise.py
README.md
README_Jaqueline_Turma05.md
analise.py

Contém o código-fonte desenvolvido em Python para leitura, transformação, limpeza e análise dos dados.

Base Varejo.csv

Base de dados original utilizada no projeto.

df_limpo.csv

Arquivo gerado após as etapas de tratamento e limpeza dos dados.

README.md

Documento com a descrição geral do projeto, metodologia, resultados e instruções de execução.

README_Jaqueline_Turma05.md

Arquivo de documentação solicitado na atividade, contendo as instruções e informações do projeto.

11. Instruções para execução
Base de dados

A base utilizada no projeto é a Base Varejo.csv, obtida a partir da base de varejo disponibilizada no Kaggle:

https://www.kaggle.com/datasets/namespaiva/base-varejo

O arquivo Base Varejo.csv deve estar na mesma pasta do arquivo analise.py.

Execução do projeto
Abra a pasta do projeto no Visual Studio Code.
Abra o arquivo analise.py.
Abra o terminal do Visual Studio Code.
Execute o comando:
py analise.py

O programa realizará as etapas de leitura, transformação, limpeza e análise da base de dados.

12. Conclusão

O projeto permitiu aplicar conceitos de análise exploratória de dados utilizando Python, desde a importação da base até o tratamento, limpeza, geração de estatísticas e identificação de padrões por meio de agrupamentos.

A etapa de tratamento foi fundamental para tornar os dados mais adequados para análise e obter resultados mais confiáveis.

O desenvolvimento do projeto também possibilitou aplicar conceitos de ETL, qualidade de dados, manipulação de arquivos CSV, Pandas, tratamento de valores nulos, conversão de tipos, estatística descritiva e agrupamento de dados.