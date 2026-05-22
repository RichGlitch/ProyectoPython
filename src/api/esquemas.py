"""Esquemas Pydantic para validación y serialización."""

from pydantic import BaseModel, Field
from typing import Optional, List
from decimal import Decimal
from datetime import datetime


class OrdenItemSchema(BaseModel):
    """Schema para un item dentro de una orden."""
    producto_id: int = Field(..., gt=0, description="ID del producto")
    nombre: str = Field(..., min_length=1, description="Nombre del producto")
    cantidad: int = Field(..., gt=0, description="Cantidad")
    precio_unitario: Decimal = Field(..., decimal_places=2, gt=0, description="Precio unitario")
    
    class Config:
        json_encoders = {
            Decimal: lambda v: float(v)
        }


class CrearOrdenRequest(BaseModel):
    """Request para crear una orden."""
    cliente_id: int = Field(..., gt=0, description="ID del cliente")
    cliente_nombre: str = Field(..., min_length=1, description="Nombre del cliente")
    items: List[OrdenItemSchema] = Field(..., min_items=1, description="Items de la orden")


class ActualizarOrdenRequest(BaseModel):
    """Request para actualizar estado de una orden."""
    estado: str = Field(
        ...,
        description="Nuevo estado (pendiente, confirmada, enviada, entregada, cancelada)"
    )


class OrdenResponse(BaseModel):
    """Response con datos de una orden."""
    id: int = Field(..., description="ID de la orden")
    cliente_id: int = Field(..., description="ID del cliente")
    cliente_nombre: str = Field(..., description="Nombre del cliente")
    items: List[OrdenItemSchema] = Field(..., description="Items de la orden")
    total: float = Field(..., description="Total de la orden")
    cantidad_items: int = Field(..., description="Cantidad total de items")
    estado: str = Field(..., description="Estado de la orden")
    fecha_creacion: datetime = Field(..., description="Fecha de creación")
    fecha_actualizacion: datetime = Field(..., description="Fecha de última actualización")
    
    class Config:
        json_encoders = {
            Decimal: lambda v: float(v),
            datetime: lambda v: v.isoformat()
        }


class ListarOrdenesResponse(BaseModel):
    """Response para listar órdenes."""
    ordenes: List[OrdenResponse]
    total: int = Field(..., description="Total de órdenes")
    pagina: int = Field(..., description="Página actual")
    tamaño: int = Field(..., description="Tamaño de página")


class ErrorResponse(BaseModel):
    """Response de error."""
    detalle: str = Field(..., description="Mensaje de error")
    codigo: Optional[str] = Field(None, description="Código de error")
