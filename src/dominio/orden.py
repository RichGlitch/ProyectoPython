from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional
from decimal import Decimal


class EstadoOrden(str, Enum):
    """Estados posibles de una orden."""
    PENDIENTE = "pendiente"
    CONFIRMADA = "confirmada"
    ENVIADA = "enviada"
    ENTREGADA = "entregada"
    CANCELADA = "cancelada"


@dataclass
class OrdenItem:
    """Item dentro de una orden."""
    producto_id: int
    nombre_producto: str
    cantidad: int
    precio_unitario: Decimal
    
    @property
    def subtotal(self) -> Decimal:
        """Calcula el subtotal del item."""
        return self.cantidad * self.precio_unitario


@dataclass
class Orden:
    """Entidad Orden - Reglas de negocio pura."""
    id: Optional[int]
    cliente_id: int
    cliente_nombre: str
    items: List[OrdenItem]
    estado: EstadoOrden = EstadoOrden.PENDIENTE
    fecha_creacion: datetime = field(default_factory=datetime.now)
    fecha_actualizacion: datetime = field(default_factory=datetime.now)
    
    @property
    def total(self) -> Decimal:
        """Calcula el total de la orden."""
        return sum(item.subtotal for item in self.items)
    
    @property
    def cantidad_items(self) -> int:
        """Retorna cantidad total de items."""
        return sum(item.cantidad for item in self.items)
    
    def es_valida(self) -> bool:
        """Valida que la orden sea correcta."""
        return (
            self.cliente_id > 0 and
            len(self.cliente_nombre) > 0 and
            len(self.items) > 0 and
            all(item.cantidad > 0 and item.precio_unitario > 0 for item in self.items)
        )
    
    def puede_ser_enviada(self) -> bool:
        """Valida si la orden puede ser enviada."""
        return self.estado == EstadoOrden.CONFIRMADA
    
    def puede_ser_cancelada(self) -> bool:
        """Valida si la orden puede ser cancelada."""
        return self.estado in (EstadoOrden.PENDIENTE, EstadoOrden.CONFIRMADA)
    
    def confirmar(self) -> None:
        """Confirma la orden."""
        if self.estado != EstadoOrden.PENDIENTE:
            raise ValueError(f"No se puede confirmar orden en estado {self.estado}")
        self.estado = EstadoOrden.CONFIRMADA
        self.fecha_actualizacion = datetime.now()
    
    def enviar(self) -> None:
        """Marca la orden como enviada."""
        if not self.puede_ser_enviada():
            raise ValueError(f"No se puede enviar orden en estado {self.estado}")
        self.estado = EstadoOrden.ENVIADA
        self.fecha_actualizacion = datetime.now()
    
    def entregar(self) -> None:
        """Marca la orden como entregada."""
        if self.estado != EstadoOrden.ENVIADA:
            raise ValueError(f"No se puede entregar orden en estado {self.estado}")
        self.estado = EstadoOrden.ENTREGADA
        self.fecha_actualizacion = datetime.now()
    
    def cancelar(self) -> None:
        """Cancela la orden."""
        if not self.puede_ser_cancelada():
            raise ValueError(f"No se puede cancelar orden en estado {self.estado}")
        self.estado = EstadoOrden.CANCELADA
        self.fecha_actualizacion = datetime.now()
