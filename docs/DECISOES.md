

# Decisões técnicas – MercadoFacil

Este documento apresenta as principais escolhas feitas durante o desenvolvimento do projeto, explicando por que cada tecnologia ou abordagem foi utilizada, quais alternativas poderiam ser adotadas e quais são suas limitações.

## wordcount

- **Problema:** Contar quantas vezes cada palavra aparece no arquivo de títulos dos produtos.
- **Escolha:** Utilizamos Python com Spark RDD, aplicando as etapas de Map, Reduce e ordenação dos resultados.
- **Alternativas consideradas:** Fazer a contagem utilizando apenas Python, com dicionários.
- **Por que a escolha:** O RDD permite trabalhar com os dados de forma distribuída e demonstra o funcionamento do modelo MapReduce.
- **Limitações e riscos:** A implementação utiliza `collect()`, trazendo todos os resultados para a memória do programa.
- **O que mudaria em outro cenário:** Com uma quantidade muito maior de dados, seria necessário evitar a coleta de todos os resultados no driver.

## stream

- **Problema:** Contabilizar os eventos da MercadoFacil conforme são recebidos.
- **Escolha:** Utilizamos Spark Structured Streaming para ler arquivos JSON e agrupar os eventos por tipo.
- **Alternativas consideradas:** Processamento em lote com Spark SQL ou utilização de ferramentas como Apache Kafka.
- **Por que a escolha:** O Structured Streaming permite trabalhar com dados em fluxo e também oferece o modo `availableNow`, utilizado para processar os arquivos disponíveis.
- **Limitações e riscos:** A implementação atual utiliza arquivos como entrada e memória como saída, não sendo uma estrutura de streaming contínuo em produção.
- **O que mudaria em outro cenário:** Se fosse necessário receber eventos continuamente, poderíamos utilizar Kafka como fonte de dados.

## NoSQL

- **Problema:** Organizar o catálogo de produtos e consultar a quantidade de produtos por categoria.
- **Escolha:** Utilizamos Python para ler e manipular os dados em JSON, mantendo os produtos em uma estrutura de documentos.
- **Alternativas consideradas:** Utilização de MongoDB ou outro banco de dados documental.
- **Por que a escolha:** O JSON permite representar os produtos de maneira flexível e facilita a consulta dos dados.
- **Limitações e riscos:** Os dados ficam armazenados em arquivos, sem os recursos de concorrência e consulta de um banco NoSQL real.
- **O que mudaria em outro cenário:** Com um catálogo maior e atualizações frequentes, utilizaria MongoDB.

## RDD

- **Problema:** Calcular a receita total de cada usuário considerando somente as compras.
- **Escolha:** Utilizamos Spark RDD, filtrando os eventos de compra, criando pares de usuário e valor e somando os valores com `reduceByKey`.
- **Alternativas consideradas:** Utilização de DataFrames ou Spark SQL.
- **Por que a escolha:** O RDD permite demonstrar diretamente as operações de transformação, redução e ordenação.
- **Limitações e riscos:** É necessário tratar manualmente a leitura e a conversão dos dados, além de utilizar `collect()` para obter o resultado.
- **O que mudaria em outro cenário:** Para análises maiores e mais complexas, daria preferência a DataFrames, que possuem otimizações próprias do Spark.

## SQL

- **Problema:** Calcular a receita das categorias a partir dos eventos de compra e dos produtos.
- **Escolha:** Utilizamos Spark SQL com tabelas temporárias e uma consulta envolvendo JOIN, WHERE, GROUP BY e ORDER BY.
- **Alternativas consideradas:** Realizar as mesmas operações utilizando RDD ou DataFrame API.
- **Por que a escolha:** SQL facilita a leitura e a organização das consultas, principalmente quando existem relacionamentos entre tabelas.
- **Limitações e riscos:** O resultado é coletado na memória antes de ser gravado em CSV.
- **O que mudaria em outro cenário:** Para consultas recorrentes em grandes volumes, avaliaria tabelas persistentes e otimizações de particionamento.

## ML

- **Problema:** Prever a conversão dos usuários utilizando as características disponíveis nos dados.
- **Escolha:** Utilizamos Python, Pandas e Scikit-learn, com um modelo Decision Tree Classifier. A acurácia registrada no teste foi de 0,9444.
- **Alternativas consideradas:** Regressão logística ou Random Forest.
- **Por que a escolha:** A árvore de decisão é relativamente simples de implementar e permite compreender melhor como o modelo realiza suas classificações.
- **Limitações e riscos:** A acurácia sozinha não garante que o modelo seja adequado. Também existe risco de sobreajuste e dependência das características escolhidas.
- **O que mudaria em outro cenário:** Com mais dados e necessidade de melhorar as previsões, testaria outros modelos e métricas, como precisão, recall e F1-score.

## NLP

- **Problema:** Identificar se as avaliações dos produtos possuem sentimento positivo, negativo ou neutro.
- **Escolha:** Utilizamos análise de sentimentos baseada em um vocabulário de palavras positivas e negativas fornecido pelo enunciado.
- **Alternativas consideradas:** Utilização de bibliotecas de NLP ou modelos de classificação de texto.
- **Por que a escolha:** A abordagem é simples, fácil de entender e atende à classificação solicitada.
- **Limitações e riscos:** O método não entende o contexto das frases, ironias ou variações das palavras.
- **O que mudaria em outro cenário:** Com uma quantidade maior de avaliações, utilizaria técnicas de processamento de linguagem natural mais avançadas.

## DW

- **Problema:** Organizar os resultados para facilitar análises e consultas sobre a receita das categorias.
- **Escolha:** Utilizamos Python para ler a receita por categoria, ordenar os resultados e gerar um ranking das cinco categorias com maior receita.
- **Alternativas consideradas:** Utilização de um banco de dados relacional ou ferramenta específica de Data Warehouse.
- **Por que a escolha:** O ranking facilita a identificação das categorias com melhor desempenho e permite gerar dados para o dashboard.
- **Limitações e riscos:** O processamento é feito a partir de arquivos CSV, sem recursos completos de um Data Warehouse.
- **O que mudaria em outro cenário:** Com maior volume e necessidade de consultas frequentes, utilizaria tabelas analíticas em um ambiente de Data Warehouse.

## visualização

- **Problema:** Organizar os resultados para permitir uma análise mais fácil das receitas e categorias.
- **Escolha:** Criamos um conjunto de dados para dashboard contendo categoria, receita, posição no ranking e percentual de participação.
- **Alternativas consideradas:** Utilização de ferramentas como Power BI ou Tableau.
- **Por que a escolha:** O CSV facilita a integração com diferentes ferramentas de visualização e permite apresentar os resultados de maneira organizada.
- **Limitações e riscos:** O arquivo não possui visualizações interativas por conta própria e depende de uma ferramenta para apresentar os gráficos.
- **O que mudaria em outro cenário:** Para uma solução mais completa, utilizaria uma ferramenta de BI conectada diretamente às tabelas analíticas.

## pipeline integrado

- **Problema:** Executar e organizar as diferentes etapas do projeto, evitando que cada processamento precise ser realizado manualmente.
- **Escolha:** Organizamos os módulos em Python e utilizamos arquivos de entrada e saída para conectar os resultados das etapas.
- **Alternativas consideradas:** Utilização de ferramentas de orquestração, como Apache Airflow.
- **Por que a escolha:** A organização modular facilita a execução, os testes e a manutenção do projeto.
- **Limitações e riscos:** A execução depende da configuração correta do ambiente e da disponibilidade dos arquivos necessários.
- **O que mudaria em outro cenário:** Com execuções frequentes e dependências mais complexas, utilizaria uma ferramenta de orquestração.

## API

- **Problema:** Disponibilizar os resultados processados para consulta.
- **Escolha:** Utilizamos Flask para criar uma API REST com endpoints de saúde, receita por categoria, ranking e resumo do pipeline.
- **Alternativas consideradas:** FastAPI ou disponibilização direta dos arquivos JSON e CSV.
- **Por que a escolha:** Flask é simples de configurar e permite criar endpoints para consultar os resultados em formato JSON.
- **Limitações e riscos:** Os dados são carregados na inicialização da aplicação, portanto precisam ser recarregados para refletir atualizações nos arquivos.
- **O que mudaria em outro cenário:** Para uma API maior, com mais usuários e validações, avaliaria FastAPI, autenticação e banco de dados.

## Nuvem (AWS)

### Alternativa ao recurso bloqueado para criar o bucket

- **Problema:** Criar o bucket S3 necessário para armazenar os dados do projeto, mesmo com a restrição encontrada no recurso convencional.
- **Escolha:** Utilizamos `awscc_s3_bucket`, por meio do provider AWSCC, como alternativa ao `aws_s3_bucket`.
- **Alternativas consideradas:** Utilizar o recurso convencional do provider AWS ou solicitar alteração das permissões da conta.
- **Por que a escolha:** Essa alternativa permitiu continuar a implementação da infraestrutura utilizando o recurso disponível no ambiente.
- **Limitações e riscos:** A utilização depende das permissões disponibilizadas pelo ambiente AWS Academy e da compatibilidade do provider.
- **O que mudaria em outro cenário:** Com as permissões necessárias, avaliaria também a utilização do recurso convencional do provider AWS.

### Definição e propósito das camadas RAW, SILVER e GOLD

- **Problema:** Organizar os dados em etapas, desde os arquivos originais até os resultados utilizados nas consultas.
- **Escolha:** Utilizamos a arquitetura em três camadas: RAW para os dados originais, SILVER para os dados tratados e GOLD para os resultados analíticos.
- **Alternativas consideradas:** Manter todos os dados em uma única camada ou utilizar somente arquivos tratados.
- **Por que a escolha:** A separação facilita a organização, a rastreabilidade e a reutilização dos dados.
- **Limitações e riscos:** A manutenção de várias camadas exige mais espaço de armazenamento e controle dos arquivos.
- **O que mudaria em outro cenário:** Com mais fontes de dados e regras de transformação, poderia adicionar outras camadas e controles de qualidade.

### Regras de validação da SILVER e tratamento dos rejeitados

- **Problema:** Evitar que dados inválidos ou duplicados prejudiquem os resultados das análises.
- **Escolha:** Utilizamos PySpark para validar eventos e produtos, verificando campos obrigatórios, tipos de evento, preços e duplicidade de identificadores. Os registros rejeitados são separados em quarentena.
- **Alternativas consideradas:** Descartar os registros inválidos ou realizar todas as validações manualmente em Python.
- **Por que a escolha:** A quarentena permite preservar os registros rejeitados e identificar os motivos da rejeição sem misturá-los aos dados válidos.
- **Limitações e riscos:** As regras dependem dos campos e condições definidos no código. Novos problemas nos dados podem exigir novas validações.
- **O que mudaria em outro cenário:** Com regras mais complexas, adotaria ferramentas específicas de qualidade e monitoramento de dados.

### Escolha das tabelas GOLD

- **Problema:** Disponibilizar informações importantes para análises de negócio.
- **Escolha:** Criamos as tabelas de quantidade de eventos por tipo e receita por categoria.
- **Alternativas consideradas:** Criar somente uma tabela consolidada ou gerar outras tabelas para usuários e produtos.
- **Por que a escolha:** As duas tabelas permitem acompanhar o comportamento dos eventos e o desempenho financeiro das categorias.
- **Limitações e riscos:** Os resultados dependem da qualidade dos dados disponíveis nas camadas anteriores.
- **O que mudaria em outro cenário:** Com novas necessidades de análise, criaria outras tabelas agregadas, como receita por usuário e evolução das compras.

### Tipo e número de workers do job

- **Problema:** Processar os arquivos utilizando os recursos disponíveis no AWS Glue.
- **Escolha:** Utilizamos AWS Glue 4.0, com workers do tipo `G.1X` e quantidade de 2 workers.
- **Alternativas consideradas:** Utilizar um número menor ou maior de workers, conforme o volume de dados.
- **Por que a escolha:** Essa configuração permitiu executar o processamento utilizando os recursos disponíveis no ambiente.
- **Limitações e riscos:** Poucos workers podem aumentar o tempo de execução, enquanto muitos podem gerar custos desnecessários.
- **O que mudaria em outro cenário:** Com aumento do volume de dados, faria testes de desempenho para ajustar o tipo e a quantidade de workers.

### Organização física dos dados comparada no Athena

- **Problema:** Consultar os dados armazenados na AWS de maneira organizada e eficiente.
- **Escolha:** Utilizamos arquivos Parquet organizados por camadas e tabelas, permitindo consultas pelo Athena.
- **Alternativas consideradas:** A comparação entre as organizações físicas dos dados deve ser registrada conforme as duas estruturas efetivamente testadas no Athena.
- **Por que a escolha:** Parquet é um formato colunar que permite consultas mais eficientes e evita a leitura de colunas desnecessárias.
- **Limitações e riscos:** A organização física precisa acompanhar as consultas realizadas. Particionamento inadequado pode aumentar o custo de leitura.
- **O que mudaria em outro cenário:** Com maior volume e consultas por período ou categoria, avaliaria particionamento e compactação dos arquivos.
