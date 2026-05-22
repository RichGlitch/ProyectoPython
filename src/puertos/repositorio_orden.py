from typing import Protocol, List, Optional
from src.dominio.orden import Orden


class RepositorioOrdenPuerto(Protocol):
    """Puerto para acceso a datos de órdenes."""
    
    def obtener(self, orden_id: int) -> Optional[Orden]:
        """Obtiene una orden por ID."""
        ...
    
    def listar(self, cliente_id: Optional[int] = None) -> List[Orden]:
        """Lista todas las órdenes o filtra por cliente."""
        ...
    
    def listar_pagina(self, pagina: int = 1, tamaño: int = 10) -> tuple[List[Orden], int]:
        """Lista órdenes con paginación. Retorna (órdenes, total)."""
        ...
    
    def crear(self, orden: Orden) -> int:
        """Crea una nueva orden. Retorna el ID generado."""
        ...
    
    def actualizar(self, orden: Orden) -> bool:
        """Actualiza una orden existente."""
        ...
    
    def eliminar(self, orden_id: int) -> bool:
        """Elimina una orden."""
        ...
    
    def contar_por_cliente(self, cliente_id: int) -> int:
        """Cuenta órdenes de un cliente."""
        ...
