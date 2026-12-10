# Arquitetura do Projeto

## 1. Visão geral

O MercadoFacil foi organizado em módulos independentes que permitem executar diferentes etapas de processamento e análise de dados.

A arquitetura busca facilitar a manutenção, a reutilização dos componentes e a integração dos resultados.

## 2. Organização dos módulos

| Módulo | Responsabilidade |
|---|---|
| WordCount | Contagem da frequência de palavras |
| RDD | Processamento distribuído com RDD |
| SQL | Consultas e agregações utilizando Spark SQL |
| Stream | Processamento de eventos em fluxo |
| NoSQL | Manipulação de documentos JSON |
| ML | Classificação utilizando Machine Learning |
| NLP | Análise de sentimentos |
| DW | Organização de dados analíticos |
| Viz | Preparação dos dados para visualização |
| API | Disponibilização dos resultados |
| Pipeline | Integração das etapas |

## 3. Fluxo geral

1. Recebimento e leitura dos dados.
2. Preparação e tratamento das informações.
3. Processamento utilizando Python e Spark.
4. Execução das análises específicas.
5. Geração de arquivos CSV e JSON.
6. Disponibilização dos resultados para consulta e visualização.

## 4. Arquitetura em nuvem

A implementação AWS utiliza os seguintes serviços:

- Amazon S3: armazenamento dos arquivos.
- AWS Glue: processamento e transformação dos dados.
- Amazon Athena: consultas analíticas.
- Terraform: definição e gerenciamento da infraestrutura.

## 5. Organização das camadas de dados

A arquitetura em nuvem considera três camadas:

- RAW: armazenamento dos dados originais.
- SILVER: dados tratados e validados.
- GOLD: dados organizados para análises.

## 6. Considerações

A separação dos módulos permite executar e testar funcionalidades individualmente, enquanto o pipeline integra as etapas do processamento.
