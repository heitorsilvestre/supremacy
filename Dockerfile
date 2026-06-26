# Usar uma imagem base oficial do Python
FROM python:3.10-slim-buster

# Definir o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copiar o arquivo de requisitos e instalar as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o código da aplicação para o diretório de trabalho
COPY . .

# Comando para rodar a aplicação quando o contêiner iniciar
CMD ["python", "main.py"]
