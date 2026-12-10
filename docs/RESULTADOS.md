# Resultados do Projeto

## 1. Objetivo

Esta documentação apresenta os principais arquivos de resultados gerados pelas etapas de processamento e análise do MercadoFacil.

## 2. Resultados gerados

| Arquivo | Descrição |
|---|---|
| catalog_query.json | Resultado relacionado às consultas do catálogo |
| dashboard_dataset.csv | Dados preparados para visualização |
| event_counts.csv | Contagem de eventos por tipo |
| ml_metrics.json | Métricas do modelo de Machine Learning |
| pipeline_summary.json | Resumo da execução do pipeline |
| revenue_by_category.csv | Receita agrupada por categoria |
| revenue_by_user.csv | Receita agrupada por usuário |
| sentiment.csv | Resultados da análise de sentimentos |
| top_categories.csv | Ranking das categorias |
| wordcount.csv | Frequência das palavras |

## 3. Resultados na AWS

O ambiente AWS também possui resultados armazenados no Amazon S3 e consultas realizadas pelo Amazon Athena.

O arquivo `aws-lab/infra/aws-lab/data/resultado-athena.csv` registra um resultado exportado da consulta.

## 4. Interpretação

Os resultados permitem analisar diferentes aspectos do comportamento dos dados, como:

- Frequência de palavras.
- Distribuição dos eventos.
- Receita por categoria e usuário.
- Sentimentos identificados nas avaliações.
- Desempenho do modelo de classificação.
- Categorias com maior participação na receita.

## 5. Observações

Os valores apresentados devem ser interpretados considerando os dados de entrada e as regras implementadas em cada módulo.
