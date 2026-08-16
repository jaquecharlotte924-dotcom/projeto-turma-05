# Projeto de Análise de Dados — Turma 05

## 1. Objetivo do projeto

O objetivo deste projeto é realizar a leitura, transformação, limpeza e análise de uma base de dados de varejo utilizando Python.

Foram utilizadas as bibliotecas `csv` e `pandas` para realizar o tratamento e a análise dos dados.

## 2. Tratamento dos dados

A base foi lida utilizando `csv.DictReader` e posteriormente transformada em um DataFrame do pandas.

Foram realizadas as seguintes etapas:

- Conversão da coluna `DATA` para o formato de data.
- Conversão das colunas numéricas para o tipo inteiro.
- Remoção de registros duplicados.
- Verificação de valores nulos.
- Tratamento da categoria de produto com a condição `if/else`.
- Criação do arquivo final `df_limpo.csv`.

Após a remoção dos registros duplicados, a base ficou com 733.447 registros.

### Tratamento da categoria de produto

Foi realizada uma verificação na coluna `PR_CAT` para identificar valores ausentes.

Quando foram encontrados valores nulos, eles foram preenchidos com a informação `Sem Categoria`.

Quando não foram encontrados valores nulos, foi apresentada uma mensagem informando que não havia categorias vazias.

## 3. Estatísticas dos clientes

A coluna `CL_FHL`, referente ao número de filhos dos clientes, apresentou os seguintes resultados:

- Média: 1,15 filhos.
- Mínimo: 0 filhos.
- Máximo: 4 filhos.
- Mediana: 0 filhos.
- Soma: 733.447 filhos.

A quantidade de registros identificados na coluna `CL_ID` foi de 840.566.

Essas estatísticas permitem compreender melhor o perfil dos clientes presentes na base de dados.

## 4. Agrupamentos dos dados

Foram realizados agrupamentos utilizando as colunas relacionadas ao gênero, estado civil, categoria de produto e segmento.

Foi utilizado o método `groupby()` do pandas para analisar a distribuição dos registros.

### Gênero e estado civil

Foi realizado um agrupamento entre as colunas `CL_GENERO` e `CL_EC`, permitindo observar a quantidade de registros para cada combinação de gênero e estado civil.

### Categoria de produto e segmento

Também foi realizado um agrupamento entre `PR_CAT` e `CL_SEG`, permitindo analisar como as categorias de produtos estão distribuídas entre os diferentes segmentos.

Esses agrupamentos ajudam a identificar diferenças na distribuição dos registros e permitem uma melhor compreensão do comportamento da base.

## 5. Insights da análise

A análise exploratória permitiu identificar algumas características importantes da base de dados.

A quantidade de filhos apresentou média de 1,15 e mediana igual a 0, indicando que pelo menos metade dos registros possui até zero filhos.

O maior número de filhos encontrado foi 4.

Os agrupamentos mostram diferenças na distribuição dos registros entre gênero, estado civil, categoria de produto e segmento.

A análise das categorias de produtos também permite observar como os produtos estão distribuídos entre os diferentes segmentos de clientes.

Essas informações podem ser utilizadas para compreender melhor o perfil dos clientes e apoiar análises relacionadas ao comportamento de consumo no varejo.

## 6. Reflexão sobre ETL e qualidade dos dados

O processo realizado segue a lógica de ETL:

- **Extração:** os dados foram extraídos do arquivo CSV.
- **Transformação:** foram realizadas conversões de tipos, tratamento de valores nulos e remoção de registros duplicados.
- **Carga:** os dados tratados foram salvos em um novo arquivo CSV chamado `df_limpo.csv`.

A qualidade dos dados é importante porque informações duplicadas, valores ausentes e tipos de dados incorretos podem prejudicar os resultados da análise.

Por isso, a etapa de limpeza foi necessária antes da geração das estatísticas e dos agrupamentos.

O tratamento dos dados tornou a base mais adequada para a análise exploratória e possibilitou obter resultados mais confiáveis.

## 7. Instruções para execução

### Base de dados

A base utilizada no projeto é a `Base Varejo.csv`, obtida a partir da base de varejo disponibilizada no Kaggle:

https://www.kaggle.com/datasets/namespaiva/base-varejo

O arquivo `Base Varejo.csv` deve estar na mesma pasta do arquivo `analise.py`.

### Execução do projeto

1. Abra a pasta do projeto no Visual Studio Code.
2. Abra o arquivo `analise.py`.
3. Abra o terminal do Visual Studio Code.
4. Execute o comando:

```bash
py analise.py