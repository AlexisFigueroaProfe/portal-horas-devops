import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import create_app  # noqa: E402

client = create_app().test_client()


def test_health_ok():
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert "service" in data and "timestamp" in data


def test_appointments_estructura():
    resp = client.get("/api/appointments")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["count"] == len(data["appointments"]) > 0
    for item in data["appointments"]:
        assert set(item) == {"id", "specialty", "date", "time", "status"}


def test_appointments_sin_datos_personales():
    texto = client.get("/api/appointments").get_data(as_text=True).lower()
    for prohibido in ("rut", "nombre", "paciente", "diagnostico", "diagnóstico"):
        assert prohibido not in texto


def test_ruta_inexistente_devuelve_404_json():
    resp = client.get("/api/ruta-inexistente")
    assert resp.status_code == 404
    assert resp.get_json()["error"] == "recurso no encontrado"