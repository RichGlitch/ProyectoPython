"""Tests de integración de la API."""

import pytest
from fastapi.testclient import TestClient
from decimal import Decimal
from src.api.main import app

client = TestClient(app)


def test_health_check():
    """Test: Health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_root():
    """Test: Root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "mensaje" in response.json()


def test_crear_orden_api():
    """Test: Crear orden vía API."""
    payload = {
        "cliente_id": 1,
        "cliente_nombre": "Juan Pérez",
        "items": [
            {
                "producto_id": 1,
                "nombre": "Laptop",
                "cantidad": 1,
                "precio_unitario": 999.99,
            }
        ],
    }
    
    response = client.post("/ordenes/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["id"] > 0


def test_obtener_orden_api():
    """Test: Obtener orden vía API."""
    # Crear primero
    payload = {
        "cliente_id": 1,
        "cliente_nombre": "Juan",
        "items": [
            {"producto_id": 1, "nombre": "Producto", "cantidad": 1, "precio_unitario": 100.0}
        ],
    }
    crear_response = client.post("/ordenes/", json=payload)
    orden_id = crear_response.json()["id"]
    
    # Obtener
    response = client.get(f"/ordenes/{orden_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == orden_id
    assert data["cliente_nombre"] == "Juan"


def test_obtener_orden_inexistente():
    """Test: Obtener orden que no existe."""
    response = client.get("/ordenes/999")
    assert response.status_code == 404


def test_listar_ordenes():
    """Test: Listar órdenes."""
    response = client.get("/ordenes/")
    assert response.status_code == 200
    data = response.json()
    assert "ordenes" in data
    assert "total" in data


def test_actualizar_estado_orden():
    """Test: Actualizar estado de orden."""
    # Crear
    payload = {
        "cliente_id": 1,
        "cliente_nombre": "Juan",
        "items": [
            {"producto_id": 1, "nombre": "Producto", "cantidad": 1, "precio_unitario": 100.0}
        ],
    }
    crear_response = client.post("/ordenes/", json=payload)
    orden_id = crear_response.json()["id"]
    
    # Actualizar
    update_payload = {"estado": "confirmada"}
    response = client.patch(f"/ordenes/{orden_id}/estado", json=update_payload)
    assert response.status_code == 204
    
    # Verificar
    get_response = client.get(f"/ordenes/{orden_id}")
    assert get_response.json()["estado"] == "confirmada"


def test_cancelar_orden():
    """Test: Cancelar orden."""
    # Crear
    payload = {
        "cliente_id": 1,
        "cliente_nombre": "Juan",
        "items": [
            {"producto_id": 1, "nombre": "Producto", "cantidad": 1, "precio_unitario": 100.0}
        ],
    }
    crear_response = client.post("/ordenes/", json=payload)
    orden_id = crear_response.json()["id"]
    
    # Cancelar
    response = client.delete(f"/ordenes/{orden_id}")
    assert response.status_code == 204
    
    # Verificar
    get_response = client.get(f"/ordenes/{orden_id}")
    assert get_response.json()["estado"] == "cancelada"
