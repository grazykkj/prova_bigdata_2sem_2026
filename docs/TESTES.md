# Testes e Validações

## 1. Objetivo

Esta documentação descreve a organização dos testes automatizados do projeto MercadoFacil.

## 2. Estrutura dos testes

Os testes estão organizados na pasta `tests/`.

| Arquivo | Objetivo |
|---|---|
| test_api.py | Validar os endpoints da API |
| test_nosql.py | Validar funcionalidades de manipulação NoSQL |
| test_wordcount.py | Validar o processamento de contagem de palavras |

## 3. Execução dos testes

Com as dependências instaladas, executar na raiz do projeto:

```bash
pytest tests/ -v
```

## 4. Validações realizadas

Os testes têm como finalidade verificar:

- Funcionamento das funcionalidades implementadas.
- Comportamento dos módulos diante das entradas utilizadas.
- Retorno esperado das operações.
- Funcionamento dos endpoints da API.
- Processamento e contagem de palavras.

## 5. Registro dos resultados

Os resultados efetivos das execuções devem ser registrados após a execução dos testes.

As evidências visuais serão adicionadas posteriormente à pasta de prints.
