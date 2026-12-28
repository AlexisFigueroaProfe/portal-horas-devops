FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Primero las dependencias: aprovecha la caché de capas de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# El servicio no corre como root
RUN useradd --system --no-create-home appuser
USER appuser

EXPOSE 5000

# Los accesos se envían a stdout para verlos con docker logs
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app:app"]