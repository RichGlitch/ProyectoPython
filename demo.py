#!/usr/bin/env python
"""Demo: Ejemplo de uso del servicio de órdenes."""

import sys
from pathlib import Path
from decimal import Decimal

# Agregar src al path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.adaptadores import (
    RepositorioOrdenMemoria,
    NotificadorConsola,
    NotificadorMock,
)
from src.aplicacion import (
    CrearOrdenUseCase,
    ObtenerOrdenUseCase,
    ListarOrdenesUseCase,
    ActualizarOrdenUseCase,
    CancelarOrdenUseCase,
)


def demo():
    """Ejecuta una demostración del sistema."""
    
    print("=" * 60)
    print("DEMO: Servicio de Gestión de Órdenes")
    print("=" * 60)
    print()
    
    # 1. Inicializar adaptadores
    repositorio = RepositorioOrdenMemoria()
    notificador = NotificadorConsola()
    
    # 2. Crear casos de uso
    crear_use_case = CrearOrdenUseCase(repositorio, notificador)
    obtener_use_case = ObtenerOrdenUseCase(repositorio)
    listar_use_case = ListarOrdenesUseCase(repositorio)
    actualizar_use_case = ActualizarOrdenUseCase(repositorio, notificador)
    cancelar_use_case = CancelarOrdenUseCase(repositorio, notificador)
    
    # 3. CREAR ORDEN 1
    print("1️⃣  Creando primera orden...")
    print("-" * 60)
    items_1 = [
        {
            "producto_id": 101,
            "nombre": "Laptop Dell XPS",
            "cantidad": 1,
            "precio_unitario": Decimal("1299.99"),
        },
        {
            "producto_id": 102,
            "nombre": "Mouse inalámbrico",
            "cantidad": 2,
            "precio_unitario": Decimal("45.50"),
        },
    ]
    
    orden_id_1 = crear_use_case.ejecutar(
        cliente_id=1001,
        cliente_nombre="Juan Pérez",
        items=items_1,
    )
    print(f"✅ Orden creada con ID: {orden_id_1}")
    print()
    
    # 4. OBTENER ORDEN
    print("2️⃣  Obteniendo detalles de la orden...")
    print("-" * 60)
    orden = obtener_use_case.ejecutar(orden_id_1)
    print(f"Cliente: {orden.cliente_nombre}")
    print(f"Items: {orden.cantidad_items}")
    print(f"Total: ${orden.total}")
    print(f"Estado: {orden.estado.value}")
    print()
    
    # 5. CREAR ORDEN 2
    print("3️⃣  Creando segunda orden...")
    print("-" * 60)
    items_2 = [
        {
            "producto_id": 201,
            "nombre": "iPhone 15 Pro",
            "cantidad": 1,
            "precio_unitario": Decimal("999.00"),
        },
    ]
    
    orden_id_2 = crear_use_case.ejecutar(
        cliente_id=1002,
        cliente_nombre="María García",
        items=items_2,
    )
    print(f"✅ Orden creada con ID: {orden_id_2}")
    print()
    
    # 6. LISTAR ÓRDENES
    print("4️⃣  Listando todas las órdenes...")
    print("-" * 60)
    ordenes, total = listar_use_case.ejecutar()
    print(f"Total de órdenes: {total}")
    for o in ordenes:
        print(f"  • Orden {o.id}: {o.cliente_nombre} - ${o.total} ({o.estado.value})")
    print()
    
    # 7. ACTUALIZAR ESTADO
    print("5️⃣  Actualizando estado de orden...")
    print("-" * 60)
    print(f"Cambiando estado de orden {orden_id_1} a 'confirmada'...")
    actualizar_use_case.ejecutar(orden_id_1, "confirmada")
    orden = obtener_use_case.ejecutar(orden_id_1)
    print(f"Nuevo estado: {orden.estado.value}")
    print()
    
    # 8. FLUJO COMPLETO DE ESTADOS
    print("6️⃣  Transitando por todos los estados...")
    print("-" * 60)
    print(f"Orden {orden_id_1}:")
    print(f"  Actual: {orden.estado.value}")
    
    actualizar_use_case.ejecutar(orden_id_1, "enviada")
    orden = obtener_use_case.ejecutar(orden_id_1)
    print(f"  → {orden.estado.value}")
    
    actualizar_use_case.ejecutar(orden_id_1, "entregada")
    orden = obtener_use_case.ejecutar(orden_id_1)
    print(f"  → {orden.estado.value} ✓")
    print()
    
    # 9. CANCELAR ORDEN
    print("7️⃣  Cancelando orden...")
    print("-" * 60)
    print(f"Cancelando orden {orden_id_2}...")
    cancelar_use_case.ejecutar(orden_id_2)
    orden = obtener_use_case.ejecutar(orden_id_2)
    print(f"Estado: {orden.estado.value}")
    print()
    
    # 10. ESTADO FINAL
    print("8️⃣  Estado final del sistema")
    print("-" * 60)
    ordenes, total = listar_use_case.ejecutar()
    print(f"Total de órdenes: {total}")
    for o in ordenes:
        estado_icon = "✅" if o.estado.value == "entregada" else "❌" if o.estado.value == "cancelada" else "⏳"
        print(f"  {estado_icon} Orden {o.id}: {o.cliente_nombre} - ${o.total} ({o.estado.value})")
    print()
    
    print("=" * 60)
    print("✨ Demo completada exitosamente!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        demo()
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
