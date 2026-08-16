Projeto de Análise de Dados — Turma 05
Base de dados

A base utilizada no projeto é a `Base Varejo.csv`, obtida a partir da base de varejo disponibilizada no Kaggle:

https://www.kaggle.com/datasets/namespaiva/base-varejo

O arquivo `Base Varejo.csv` deve estar na mesma pasta do arquivo `analise.py`.

### Execução do projeto

1. Abra a pasta do projeto no Visual Studio Code.
2. Abra o arquivo `analise.py`.
3. Abra o terminal do Visual Studio Code.
4. Execute o comando:



1. Objetivo do projeto

O objetivo deste projeto é realizar a leitura, transformação, limpeza e análise de uma base de dados de varejo utilizando Python.

Foram utilizadas as bibliotecas csv e pandas para realizar o tratamento e a análise dos dados.

2. Tratamento dos dados

A base foi lida utilizando csv.DictReader e posteriormente transformada em um DataFrame do pandas.

Foram realizadas as seguintes etapas:

Conversão da coluna DATA para o formato de data.
Conversão das colunas numéricas para o tipo inteiro.
Remoção de registros duplicados.
Verificação de valores nulos.
Tratamento da categoria de produto com a condição if/else.
Criação do arquivo final df_limpo.csv.

Após a remoção dos registros duplicados, a base ficou com 733.447 registros.

3. Estatísticas dos clientes

A coluna CL_FHL, referente ao número de filhos dos clientes, apresentou os seguintes resultados:

Média: 1,15 filhos.
Mínimo: 0 filhos.
Máximo: 4 filhos.
Mediana: 0 filhos.
Total de filhos registrados: 840.566.
4. Padrões encontrados

Foram realizados agrupamentos utilizando duas combinações de colunas:

CL_GENERO + CL_EC
PR_CAT + CL_SEG

Esses agrupamentos permitiram observar a distribuição dos registros de acordo com características dos clientes, categorias de produtos e segmentos.

No agrupamento por gênero e estado civil, por exemplo, foram observadas diferenças na quantidade de registros entre as combinações.

5. Insights da análise
A base possui 733.447 registros após a remoção das duplicidades.
A média de filhos dos clientes é de aproximadamente 1,15.
Existem clientes sem filhos, pois o menor valor encontrado foi 0.
O maior número de filhos encontrado foi 4.
A mediana igual a 0 indica que pelo menos metade dos registros possui até 0 filhos.
Os agrupamentos mostram diferenças na distribuição dos registros entre gênero, estado civil, categoria de produto e segmento.
6. Reflexão sobre ETL e qualidade dos dados

O processo realizado segue a lógica de ETL: os dados foram extraídos do arquivo CSV, transformados por meio da conversão de tipos, tratamento de valores e remoção de duplicidades, e posteriormente salvos em um novo arquivo tratado.

A qualidade dos dados é importante porque informações duplicadas, valores ausentes e tipos de dados incorretos podem prejudicar os resultados da análise. Por isso, a etapa de limpeza foi necessária antes da geração das estatísticas e dos agrupamentos.