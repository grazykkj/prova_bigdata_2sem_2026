#!/bin/bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
    echo "Uso: ./run_crawler.sh <nome-do-crawler>"
    exit 1
fi

CRAWLER="$1"

echo "Iniciando crawler: $CRAWLER"

aws glue start-crawler --name "$CRAWLER"

while true; do
    STATUS=$(aws glue get-crawler \
        --name "$CRAWLER" \
        --query 'Crawler.State' \
        --output text)

    echo "Estado: $STATUS"

    if [ "$STATUS" = "READY" ]; then
        break
    fi

    sleep 20
done

CRAWL_STATUS=$(aws glue get-crawler \
    --name "$CRAWLER" \
    --query 'Crawler.LastCrawl.Status' \
    --output text)

echo "Resultado da descoberta: $CRAWL_STATUS"

if [ "$CRAWL_STATUS" != "SUCCEEDED" ]; then
    echo "Crawler nao concluiu com sucesso."
    exit 1
fi

echo "Crawler concluido!"
