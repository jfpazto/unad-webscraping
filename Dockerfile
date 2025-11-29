FROM python:3.10-slim

WORKDIR /app

# Copiar requirements primero para aprovechar cache de Docker
COPY requeriments.txt .
RUN pip install -r requeriments.txt

# Copiar el código
COPY . .

# Crear __init__.py para que src sea un paquete
RUN touch src/__init__.py

EXPOSE 8021

# Configurar PYTHONPATH
ENV PYTHONPATH=/app

# Comando por defecto (BATCH)
CMD ["python", "src/batch/batch_extractor.py"]
