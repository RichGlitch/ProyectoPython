"""Tests de repositorio en memoria."""

import pytest
from decimal import Decimal
from src.adaptadores.repositorio_memoria import RepositorioOrdenMemoria
from src.dominio.orden import Orden, OrdenItem


@pytest.fixture
def repositorio():
    """Repositorio para pruebas."""
    return RepositorioOrdenMemoria()


@pytest.fixture
def orden_sample():
    """Orden de ejemplo."""
    items = [OrdenItem(1, "Producto", 1, Decimal("100.00"))]
    return Orden(None, 1, "Cliente", items)


def test_crear_orden(repositorio, orden_sample):
    """Test: Crear orden en repositorio."""
    orden_id = repositorio.crear(orden_sample)
    assert orden_id == 1


def test_obtener_orden(repositorio, orden_sample):
    """Test: Obtener orden del repositorio."""
    orden_id = repositorio.crear(orden_sample)
    orden = repositorio.obtener(orden_id)
    assert orden is not None
    assert orden.id == orden_id


def test_listar_ordenes(repositorio, orden_sample):
    """Test: Listar órdenes."""
    repositorio.crear(orden_sample)
    repositorio.crear(orden_sample)
    
    ordenes = repositorio.listar()
    assert len(ordenes) == 2


def test_actualizar_orden(repositorio, orden_sample):
    """Test: Actualizar orden."""
    orden_id = repositorio.crear(orden_sample)
    
    orden = repositorio.obtener(orden_id)
    orden.cliente_nombre = "Nuevo Nombre"
    
    resultado = repositorio.actualizar(orden)
    assert resultado is True
    
    orden_actualizada = repositorio.obtener(orden_id)
    assert orden_actualizada.cliente_nombre == "Nuevo Nombre"


def test_eliminar_orden(repositorio, orden_sample):
    """Test: Eliminar orden."""
    orden_id = repositorio.crear(orden_sample)
    
    resultado = repositorio.eliminar(orden_id)
    assert resultado is True
    
    orden = repositorio.obtener(orden_id)
    assert orden is None


def test_contar_por_cliente(repositorio, orden_sample):
    """Test: Contar órdenes por cliente."""
    repositorio.crear(orden_sample)
    repositorio.crear(orden_sample)
    
    count = repositorio.contar_por_cliente(1)
    assert count == 2
