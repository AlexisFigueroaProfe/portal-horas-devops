# portal-horas-devops

Portal de disponibilidad de horas médicas para una red de centros de atención ambulatoria.
Proyecto académico (DevOps): **todos los datos son ficticios**; no hay nombres, RUT ni datos clínicos.

## Arquitectura

- **frontend**: Nginx sirve la interfaz (`frontend/src`) en http://localhost:8080 y redirige `/api/` a la API.
- **api**: API mínima en Python/Flask (gunicorn) con `/api/health` y `/api/appointments`.
- **Docker Compose** (`compose.yaml`): dos servicios, red interna, healthchecks y `depends_on`.
- **GitHub Actions** (`.github/workflows/devops-pipeline.yml`): validar, probar, auditar seguridad, construir, prueba de salud y deploy simulado.

## Requisitos

Git, Docker Desktop (iniciado, con Docker Compose) y un navegador.

## Ejecución local

```bash
git clone https://github.com/AlexisFigueroaProfe/portal-horas-devops.git
cd portal-horas-devops
cp .env.example .env
docker compose config
docker compose build
docker compose up -d
docker compose ps
```

- Interfaz: http://localhost:8080
- Salud de la API: http://localhost:8080/api/health
- Horas ficticias: http://localhost:8080/api/appointments

## Pruebas de la API

```bash
cd api
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt pytest==9.2.0
python -m pytest -v
```

## Monitoreo

```bash
docker compose ps
docker logs portal-horas-frontend
docker logs portal-horas-api
docker stats --no-stream
```

## Seguridad

- `.env` está en `.gitignore`; solo se versiona `.env.example` con valores ficticios.
- Dependencias de Python con versión fija en `api/requirements.txt`.
- El pipeline verifica que `.env` no esté versionado, busca patrones de credenciales y audita dependencias con `pip-audit`.

## Detener

```bash
docker compose down
```

## Evidencias

Las capturas del informe se guardan en la carpeta `evidence/`.