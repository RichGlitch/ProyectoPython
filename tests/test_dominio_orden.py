"""Tests de unidad para el dominio."""

import pytest
from decimal import Decimal
from src.dominio.orden import Orden, OrdenItem, EstadoOrden


@pytest.fixture
def items_validos():
    """Items válidos para pruebas."""
    return [
        OrdenItem(
            producto_id=1,
            nombre_producto="Laptop",
            cantidad=1,
            precio_unitario=Decimal("999.99"),
        ),
        OrdenItem(
            producto_id=2,
            nombre_producto="Mouse",
            cantidad=2,
            precio_unitario=Decimal("25.50"),
        ),
    ]


@pytest.fixture
def orden_valida(items_validos):
    """Orden válida para pruebas."""
    return Orden(
        id=None,
        cliente_id=1,
        cliente_nombre="Juan Pérez",
        items=items_validos,
    )


def test_crear_orden_valida(orden_valida):
    """Test: Crear una orden válida."""
    assert orden_valida.es_valida() is True
    assert orden_valida.cliente_id == 1
    assert len(orden_valida.items) == 2


def test_total_orden(orden_valida):
    """Test: Calcular total de orden."""
    total_esperado = Decimal("1050.99")  # 999.99 + (2 * 25.50)
    assert orden_valida.total == total_esperado


def test_cantidad_items(orden_valida):
    """Test: Contar items en orden."""
    assert orden_valida.cantidad_items == 3  # 1 + 2


def test_orden_sin_items():
    """Test: Orden sin items no es válida."""
    orden = Orden(
        id=None,
        cliente_id=1,
        cliente_nombre="Cliente",
        items=[],
    )
    assert orden.es_valida() is False


def test_orden_sin_cliente_id():
    """Test: Orden sin cliente_id no es válida."""
    orden = Orden(
        id=None,
        cliente_id=0,
        cliente_nombre="Cliente",
        items=[OrdenItem(1, "Producto", 1, Decimal("10.00"))],
    )
    assert orden.es_valida() is False


def test_confirmar_orden(orden_valida):
    """Test: Confirmar una orden pendiente."""
    assert orden_valida.estado == EstadoOrden.PENDIENTE
    orden_valida.confirmar()
    assert orden_valida.estado == EstadoOrden.CONFIRMADA


def test_no_confirmar_orden_confirmada(orden_valida):
    """Test: No se puede confirmar orden ya confirmada."""
    orden_valida.confirmar()
    with pytest.raises(ValueError):
        orden_valida.confirmar()


def test_transicion_estados_completa(orden_valida):
    """Test: Transición completa de estados."""
    assert orden_valida.estado == EstadoOrden.PENDIENTE
    
    orden_valida.confirmar()
    assert orden_valida.estado == EstadoOrden.CONFIRMADA
    
    orden_valida.enviar()
    assert orden_valida.estado == EstadoOrden.ENVIADA
    
    orden_valida.entregar()
    assert orden_valida.estado == EstadoOrden.ENTREGADA


def test_cancelar_orden_pendiente(orden_valida):
    """Test: Cancelar orden pendiente."""
    assert orden_valida.puede_ser_cancelada() is True
    orden_valida.cancelar()
    assert orden_valida.estado == EstadoOrden.CANCELADA


def test_no_cancelar_orden_entregada(orden_valida):
    """Test: No se puede cancelar orden entregada."""
    orden_valida.confirmar()
    orden_valida.enviar()
    orden_valida.entregar()
    assert orden_valida.puede_ser_cancelada() is False
    
    with pytest.raises(ValueError):
        orden_valida.cancelar()


def test_subtotal_item():
    """Test: Calcular subtotal de item."""
    item = OrdenItem(1, "Producto", 5, Decimal("10.00"))
    assert item.subtotal == Decimal("50.00")
