"""Tests de casos de uso."""

import pytest
from decimal import Decimal
from src.aplicacion import (
    CrearOrdenUseCase,
    ObtenerOrdenUseCase,
    ListarOrdenesUseCase,
    ActualizarOrdenUseCase,
    CancelarOrdenUseCase,
)
from src.adaptadores import RepositorioOrdenMemoria, NotificadorMock
from src.dominio.orden import Orden, OrdenItem, EstadoOrden


@pytest.fixture
def repositorio():
    """Repositorio en memoria para pruebas."""
    return RepositorioOrdenMemoria()


@pytest.fixture
def notificador():
    """Notificador mock para pruebas."""
    return NotificadorMock()


@pytest.fixture
def items_dict():
    """Items para crear orden."""
    return [
        {
            "producto_id": 1,
            "nombre": "Laptop",
            "cantidad": 1,
            "precio_unitario": Decimal("999.99"),
        }
    ]


def test_crear_orden(repositorio, notificador, items_dict):
    """Test: Caso de uso crear orden."""
    use_case = CrearOrdenUseCase(repositorio, notificador)
    
    orden_id = use_case.ejecutar(
        cliente_id=1,
        cliente_nombre="Juan",
        items=items_dict,
    )
    
    assert orden_id == 1
    assert len(notificador.historial) == 1
    assert notificador.historial[0][0] == "creada"


def test_crear_orden_invalida(repositorio, notificador):
    """Test: No se puede crear orden sin items."""
    use_case = CrearOrdenUseCase(repositorio, notificador)
    
    with pytest.raises(ValueError):
        use_case.ejecutar(
            cliente_id=1,
            cliente_nombre="Juan",
            items=[],
        )


def test_obtener_orden(repositorio, notificador, items_dict):
    """Test: Caso de uso obtener orden."""
    # Crear primera
    crear_use_case = CrearOrdenUseCase(repositorio, notificador)
    orden_id = crear_use_case.ejecutar(1, "Juan", items_dict)
    
    # Obtener
    obtener_use_case = ObtenerOrdenUseCase(repositorio)
    orden = obtener_use_case.ejecutar(orden_id)
    
    assert orden.id == orden_id
    assert orden.cliente_nombre == "Juan"


def test_obtener_orden_inexistente(repositorio):
    """Test: Obtener orden que no existe."""
    use_case = ObtenerOrdenUseCase(repositorio)
    
    with pytest.raises(ValueError):
        use_case.ejecutar(999)


def test_listar_ordenes(repositorio, notificador, items_dict):
    """Test: Listar órdenes."""
    # Crear varias
    crear_use_case = CrearOrdenUseCase(repositorio, notificador)
    for i in range(3):
        crear_use_case.ejecutar(i + 1, f"Cliente {i}", items_dict)
    
    # Listar
    listar_use_case = ListarOrdenesUseCase(repositorio)
    ordenes, total = listar_use_case.ejecutar()
    
    assert len(ordenes) == 3
    assert total == 3


def test_actualizar_orden_estado(repositorio, notificador, items_dict):
    """Test: Actualizar estado de orden."""
    # Crear
    crear_use_case = CrearOrdenUseCase(repositorio, notificador)
    orden_id = crear_use_case.ejecutar(1, "Juan", items_dict)
    
    # Actualizar
    actualizar_use_case = ActualizarOrdenUseCase(repositorio, notificador)
    actualizar_use_case.ejecutar(orden_id, "confirmada")
    
    # Verificar
    orden = repositorio.obtener(orden_id)
    assert orden.estado == EstadoOrden.CONFIRMADA


def test_cancelar_orden(repositorio, notificador, items_dict):
    """Test: Cancelar orden."""
    # Crear
    crear_use_case = CrearOrdenUseCase(repositorio, notificador)
    orden_id = crear_use_case.ejecutar(1, "Juan", items_dict)
    
    # Cancelar
    cancelar_use_case = CancelarOrdenUseCase(repositorio, notificador)
    cancelar_use_case.ejecutar(orden_id)
    
    # Verificar
    orden = repositorio.obtener(orden_id)
    assert orden.estado == EstadoOrden.CANCELADA
