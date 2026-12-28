"""API mínima del portal de disponibilidad de horas médicas.

Todos los datos son FICTICIOS: no incluyen nombres, RUT ni datos clínicos.
"""
import os
from datetime import datetime, timezone

from flask import Flask, jsonify

# Horas médicas ficticias (solo especialidad, fecha, hora y estado).
APPOINTMENTS = [
    {"id": 1, "specialty": "Medicina General", "date": "2027-01-12", "time": "09:00", "status": "disponible"},
    {"id": 2, "specialty": "Pediatría", "date": "2027-01-12", "time": "10:30", "status": "disponible"},
    {"id": 3, "specialty": "Cardiología", "date": "2027-01-13", "time": "15:00", "status": "reservada"},
    {"id": 4, "specialty": "Dermatología", "date": "2027-01-14", "time": "11:15", "status": "disponible"},
    {"id": 5, "specialty": "Medicina General", "date": "2027-01-14", "time": "16:45", "status": "disponible"},
]


def create_app():
    app = Flask(__name__)
    service_name = os.getenv("SERVICE_NAME", "portal-horas-api")
    environment = os.getenv("APP_ENV", "dev")

    @app.get("/api/health")
    def health():
        return jsonify(
            status="ok",
            service=service_name,
            environment=environment,
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )

    @app.get("/api/appointments")
    def appointments():
        return jsonify(count=len(APPOINTMENTS), appointments=APPOINTMENTS)

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify(error="recurso no encontrado"), 404

    return app


app = create_app()

if __name__ == "__main__":
    # Solo para desarrollo local; en el contenedor se usa gunicorn.
    app.run(host="127.0.0.1", port=5000)