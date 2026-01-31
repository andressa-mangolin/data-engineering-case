# Case Engenharia de Dados

## Visão Geral

Este projeto é um case prático de Engenharia de Dados, cujo objetivo é construir um pipeline capaz de:

* Ingerir dados incrementais a partir de um arquivo Excel
* Aplicar validações de qualidade de dados
* Manter o estado mais recente das entidades
* Disponibilizar dados consolidados para análise
* Integrar com serviços AWS (S3, Glue e Athena)

O pipeline foi desenvolvido em Python, seguindo boas práticas de engenharia de software e arquitetura de dados.

## Arquitetura do Pipeline

O projeto segue uma arquitetura em camadas, inspirada no modelo Medallion:

* Raw: dados brutos validados, armazenados no S3 em formato Parquet
* Stage: dados processados e consolidados com Spark e Delta Lake
* Analytics: dados prontos para consumo analítico

```text
S3
├── raw/
├── stage/
└── analytics/
```

## Estrutura do Projeto

```text
case-engenharia-dados/
├── data/
│   └── input                           # Pasta para arquivos de entrada
|       └── dados_entrada.xlsx          # Arquivo de entrada
├── infra/
│   └── test_s3.py                      # Teste de conectividade com o S3
├── pipeline/
│   ├── ingestion_raw.py                # Ingestão e validação dos dados
│   ├── stage_clientes.py               # Processamento incremental (clientes)
│   ├── stage_enderecos.py              # Processamento incremental (endereços)
│   └── analytics_clientes.py
├── utils/
│   ├── validations.py
│   ├── spark.py
│   └── logger.py
├── main.py                             # Orquestração do pipeline
├── requirements.txt
├── .env                                # Variáveis de ambiente (não versionado)
├── .gitignore
└── README.md
└── setup_project.py                    #cria as pastas do projeto


```

## Pré-requisitos

* Python 3.8+
* Conta AWS com acesso ao S3
* Bucket S3 previamente criado
* Java 8+ (necessário para Spark)
* Git

## Configuração do Ambiente

Clone o repositório:

```text
git clone <url-do-repositorio>
cd case-engenharia-dados
```

Crie o arquivo .env na raiz do projeto:

```text
AWS_ACCESS_KEY_ID=seu_access_key
AWS_SECRET_ACCESS_KEY=seu_secret_key
AWS_REGION=us-east-1
S3_BUCKET=nome-do-bucket
```

O arquivo .env não deve ser versionado.

Instale as dependências:

```text
pip install -r requirements.txt
```


## Validação do Ambiente

Antes de executar o pipeline, valide a conectividade com o S3:

```text
python infra/test_s3.py
```

Resultado esperado:

```text
Conexão com S3 OK!
Arquivos encontrados: [...]
```

## Execução do Pipeline

Após validar o ambiente, execute o pipeline principal:

```text
python main.py
```

O script irá executar, de forma sequencial:

```text
1- Ingestão e validação dos dados (camada Raw)
2- Processamento incremental e consolidação (Stage)
3- Geração da camada analítica (Analytics)
```


## Testes

(Opcional)
Testes unitários podem ser executados com:

```text
pytest
```

## Decisões Arquiteturais

* Uso do S3 como data lake
* Separação em camadas para garantir rastreabilidade e qualidade
* Uso de Delta Lake para merge incremental e idempotência
* Configurações externas via .env
* Logging estruturado para auditoria e debugging

## Observações

* O script test_s3.py é utilizado apenas para validação de ambiente.
* Credenciais AWS não devem ser versionadas.
* Caso o Delta Lake não esteja disponível no ambiente, a limitação será documentada.

## Autor

Projeto desenvolvido como parte de um desafio técnico de Engenharia de Dados.










## -


##
##
##
##
##
##
##
##


##


### Estrutura de Pastas Sugerida

```text
case-engenharia-dados/
├── infra/                  # Scripts de infraestrutura
│   └── glue_crawler.py     # Criação do crawler via boto3 [cite: 53, 100]
├── pipeline/               # Camadas de processamento [cite: 86, 87]
│   ├── ingestion_raw.py    # Leitura do Excel e validações [cite: 15, 19]
│   ├── stage_merges.py     # Merge incremental com Delta Lake [cite: 32, 37]
│   └── analytics_join.py   # Joins e camada final para Athena [cite: 43, 50]
├── utils/                  # Código reutilizável [cite: 66]
│   ├── validations.py      # Lógica de CPF, CEP e e-mail [cite: 21, 22, 23]
│   ├── spark_session.py    # Configuração do Spark e Delta [cite: 73, 74]
│   └── logger_config.py    # Logging estruturado [cite: 62, 80]
├── main.py                 # Orquestrador do pipeline completo [cite: 91]
├── requirements.txt        # Dependências do projeto [cite: 93]
├── .env                    # Configurações externas (Bucket, caminhos) [cite: 64, 92]
└── README.md               # Documentação completa [cite: 94]





# Projeto Data Engineering Case

## Visão Geral

## Setup do Ambiente

## Como Executar

## Arquitetura

## Decisões Arquiteturais   ← AQUI

As validações dos dados foram aplicadas na etapa de ingestão, conforme solicitado no enunciado. Assim, apenas registros válidos são armazenados na camada raw, e os inválidos são registrados em log.




## Tecnologias Utilizadas