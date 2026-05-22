"""Router de órdenes para la API."""

from fastapi import APIRouter, HTTPException, Query
from decimal import Decimal
from src.api.esquemas import (
    CrearOrdenRequest,
    ActualizarOrdenRequest,
    OrdenResponse,
    ListarOrdenesResponse,
)
from src.api.inyector import obtener_inyector
from src.dominio.orden import OrdenItem

router = APIRouter(prefix="/ordenes", tags=["Órdenes"])


@router.post("/", response_model=dict, status_code=201)
async def crear_orden(request: CrearOrdenRequest):
    """
    Crea una nueva orden.
    
    - **cliente_id**: ID único del cliente
    - **cliente_nombre**: Nombre del cliente
    - **items**: Lista de items (producto_id, nombre, cantidad, precio_unitario)
    """
    try:
        inyector = obtener_inyector()
        items_dict = [
            {
                "producto_id": item.producto_id,
                "nombre": item.nombre,
                "cantidad": item.cantidad,
                "precio_unitario": item.precio_unitario,
            }
            for item in request.items
        ]
        
        orden_id = inyector.crear_orden_use_case.ejecutar(
            cliente_id=request.cliente_id,
            cliente_nombre=request.cliente_nombre,
            items=items_dict,
        )
        
        return {
            "id": orden_id,
            "mensaje": f"Orden {orden_id} creada exitosamente"
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@router.get("/{orden_id}", response_model=dict)
async def obtener_orden(orden_id: int):
    """Obtiene los detalles de una orden específica."""
    try:
        inyector = obtener_inyector()
        orden = inyector.obtener_orden_use_case.ejecutar(orden_id)
        
        return {
            "id": orden.id,
            "cliente_id": orden.cliente_id,
            "cliente_nombre": orden.cliente_nombre,
            "estado": orden.estado.value,
            "total": float(orden.total),
            "cantidad_items": orden.cantidad_items,
            "items": [
                {
                    "producto_id": item.producto_id,
                    "nombre": item.nombre_producto,
                    "cantidad": item.cantidad,
                    "precio_unitario": float(item.precio_unitario),
                    "subtotal": float(item.subtotal),
                }
                for item in orden.items
            ],
            "fecha_creacion": orden.fecha_creacion.isoformat(),
            "fecha_actualizacion": orden.fecha_actualizacion.isoformat(),
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@router.get("/")
async def listar_ordenes(
    cliente_id: int = Query(None, description="Filtrar por cliente"),
    pagina: int = Query(1, ge=1, description="Número de página"),
    tamaño: int = Query(10, ge=1, le=100, description="Tamaño de página"),
):
    """Lista todas las órdenes con paginación."""
    try:
        inyector = obtener_inyector()
        ordenes, total = inyector.listar_ordenes_use_case.ejecutar(
            cliente_id=cliente_id,
            pagina=pagina,
            tamaño=tamaño,
        )
        
        return {
            "ordenes": [
                {
                    "id": orden.id,
                    "cliente_id": orden.cliente_id,
                    "cliente_nombre": orden.cliente_nombre,
                    "estado": orden.estado.value,
                    "total": float(orden.total),
                    "cantidad_items": orden.cantidad_items,
                }
                for orden in ordenes
            ],
            "total": total,
            "pagina": pagina,
            "tamaño": tamaño,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@router.patch("/{orden_id}/estado", status_code=204)
async def actualizar_estado_orden(orden_id: int, request: ActualizarOrdenRequest):
    """
    Actualiza el estado de una orden.
    
    Estados válidos: pendiente, confirmada, enviada, entregada, cancelada
    """
    try:
        inyector = obtener_inyector()
        inyector.actualizar_orden_use_case.ejecutar(orden_id, request.estado)
        return None
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@router.delete("/{orden_id}", status_code=204)
async def cancelar_orden(orden_id: int):
    """Cancela una orden (si es posible)."""
    try:
        inyector = obtener_inyector()
        inyector.cancelar_orden_use_case.ejecutar(orden_id)
        return None
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
