# Infraestrutura em Nuvem — Projeto MercadoFacil

## 1. Visão geral

O projeto MercadoFacil utiliza serviços da Amazon Web Services (AWS) para implementar uma arquitetura de processamento e armazenamento de Big Data.

A infraestrutura foi provisionada utilizando Terraform, permitindo a criação e o gerenciamento dos recursos de maneira automatizada.

## 2. Serviços AWS utilizados

| Serviço | Finalidade |
|---|---|
| Amazon S3 | Armazenamento dos dados e resultados do processamento |
| AWS Glue Data Catalog | Catálogo e organização dos dados |
| AWS Glue Crawler | Identificação automática dos esquemas dos arquivos |
| AWS Glue ETL | Processamento e transformação dos dados |
| Amazon Athena | Consultas SQL diretamente sobre os dados armazenados no S3 |
| Terraform | Provisionamento e gerenciamento da infraestrutura |

## 3. Organização do Data Lake

O bucket utilizado no projeto foi:

`mercadofacil-355738539729-bigdata-2026`

Os dados foram organizados nas seguintes camadas:

- **Raw:** armazenamento dos dados originais.
- **Silver:** dados processados e estruturados.
- **Gold:** dados preparados para análises.
- **Quarentena:** armazenamento de registros que necessitam de tratamento ou validação.
- **Scripts:** armazenamento do código utilizado no processamento.
- **Athena-results:** armazenamento dos resultados das consultas SQL.

## 4. Processamento com AWS Glue

Foi desenvolvido um job ETL em Python utilizando AWS Glue 4.0.

O processamento contemplou a leitura dos dados de entrada, transformações e gravação dos resultados nas camadas do Data Lake.

Também foi configurado um crawler para identificar os arquivos da camada Gold e atualizar o catálogo de dados.

O banco de dados criado no Glue Data Catalog foi:

`mercadofacil_catalog`

## 5. Consultas com Amazon Athena

O Amazon Athena foi utilizado para executar consultas SQL sobre os dados disponibilizados no Data Lake.

Foram gerados resultados analíticos, incluindo:

- Contagem de eventos.
- Receita por categoria.

Os resultados foram armazenados no diretório `athena-results` do bucket S3.

## 6. Infraestrutura como código

A infraestrutura foi definida utilizando Terraform.

Os arquivos principais são:

- `main.tf`: definição dos recursos AWS.
- `variables.tf`: declaração das variáveis.
- `outputs.tf`: saídas da infraestrutura.
- `versions.tf`: versões e provedores necessários.
- `terraform.tfvars.example`: exemplo de configuração das variáveis.

As credenciais reais não devem ser versionadas no Git.

## 7. Recursos provisionados

Durante a execução do projeto, foram provisionados:

- Bucket S3 para o Data Lake.
- Banco de dados no AWS Glue.
- Crawler do AWS Glue.
- Job ETL do AWS Glue.

A infraestrutura foi utilizada para executar o processamento e armazenar os resultados.

## 8. Encerramento da infraestrutura

Após a execução e validação do ambiente, foi realizado o encerramento dos recursos utilizando Terraform.

O primeiro comando `terraform destroy` removeu os recursos do Glue, mas não conseguiu excluir o bucket S3 porque ainda existiam arquivos armazenados.

Os objetos foram identificados utilizando:

`aws s3 ls s3://mercadofacil-355738539729-bigdata-2026 --recursive --summarize`

Em seguida, os arquivos foram removidos com:

`aws s3 rm s3://mercadofacil-355738539729-bigdata-2026 --recursive`

Após a limpeza do bucket, foi possível concluir a destruição da infraestrutura.

A verificação final com `terraform state list` não apresentou recursos gerenciados, indicando que o estado do Terraform estava vazio.

## 9. Segurança e boas práticas

- Não versionar credenciais AWS.
- Não enviar arquivos `terraform.tfstate` ao Git.
- Não versionar arquivos `terraform.tfvars` com valores reais.
- Utilizar variáveis para configurações específicas do ambiente.
- Remover recursos não utilizados para evitar custos desnecessários.

## 10. Conclusão

A implementação demonstrou a utilização de serviços AWS na construção de um ambiente de Big Data, contemplando armazenamento em Data Lake, processamento ETL, catálogo de dados e consultas analíticas.

O Terraform permitiu automatizar o provisionamento e o encerramento dos recursos, facilitando a reprodução e o gerenciamento da infraestrutura.

## Execução do ambiente em nuvem
Pré-requisitos

Para executar a infraestrutura, são necessários:

Conta AWS Academy com acesso aos serviços utilizados.
AWS CLI configurada e autenticada.
Terraform instalado.
Permissões para utilizar S3, AWS Glue, IAM e Athena.
Python e dependências necessárias para o processamento.
Provisionamento da infraestrutura

A infraestrutura é definida utilizando Terraform, permitindo organizar os recursos AWS em arquivos de configuração.

Os arquivos principais são:

main.tf: definição dos recursos da infraestrutura.
variables.tf: declaração das variáveis.
outputs.tf: saídas da infraestrutura.
versions.tf: versões dos providers e do Terraform.
terraform.tfvars.example: exemplo de configuração das variáveis.

Para inicializar e validar o Terraform:

bash
terraform init
terraform validate
terraform plan


Após conferir o planejamento, o provisionamento pode ser realizado com:

bash
terraform apply

Envio dos dados

O script upload_data.sh é responsável pelo envio dos arquivos de dados para o armazenamento S3, respeitando a organização definida para o projeto.

Processamento com AWS Glue

O processamento é realizado pelo job etl_job.py, desenvolvido com PySpark.

O fluxo contempla:

Leitura dos dados de entrada.
Validação dos registros.
Separação dos registros válidos e rejeitados.
Organização dos dados nas camadas RAW, SILVER e GOLD.
Geração das tabelas analíticas.

A configuração utilizada no projeto considera AWS Glue 4.0, com dois workers do tipo G.1X.

Catálogo e consultas Athena

O AWS Glue Crawler permite catalogar os dados armazenados, disponibilizando suas estruturas para consulta.

O Amazon Athena é utilizado para executar consultas SQL sobre os dados catalogados, permitindo analisar os resultados produzidos pelo processamento.

O script athena_query.sh reúne os comandos utilizados para executar as consultas.

Organização dos scripts
Script	Responsabilidade
upload_data.sh	Envio dos arquivos ao S3
run_glue.sh	Execução do job Glue
run_crawler.sh	Atualização do catálogo
athena_query.sh	Consultas no Athena
destroy.sh	Remoção da infraestrutura
Encerramento do ambiente

Após concluir os testes, os recursos podem ser removidos utilizando o procedimento de destruição definido no projeto.

É importante verificar os recursos existentes antes da remoção, especialmente buckets e objetos S3 que possam conter dados necessários para a entrega.

Considerações finais

A arquitetura demonstra a utilização de serviços gerenciados da AWS para armazenamento, processamento e consulta de grandes volumes de dados.

A separação em camadas facilita a rastreabilidade e a organização das informações, enquanto Terraform permite documentar e reproduzir a infraestrutura.

A execução depende das permissões disponibilizadas pela conta AWS Academy e dos recursos efetivamente provisionados.