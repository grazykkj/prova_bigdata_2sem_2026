

FROM python:3.10-slim-bookworm

# Java 17 e utilitários para o Spark
RUN apt-get update && apt-get install -y --no-install-recommends \
    openjdk-17-jdk-headless \
    procps \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Configuração Java
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"

# Diretório do projeto
WORKDIR /app

# Caminho dos módulos Python
ENV PYTHONPATH=/app

# Dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código do projeto
COPY . .

CMD ["python", "-m", "pytest", "-q"]
