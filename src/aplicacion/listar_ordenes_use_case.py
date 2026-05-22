"""Caso de uso: Listar órdenes."""

from typing import Optional
from src.dominio.orden import Orden
from src.puertos.repositorio_orden import RepositorioOrdenPuerto


class ListarOrdenesUseCase:
    """Caso de uso para listar órdenes."""
    
    def __init__(self, repositorio: RepositorioOrdenPuerto):
        """
        Inicializa el caso de uso.
        
        Args:
            repositorio: Implementación del puerto de repositorio
        """
        self.repositorio = repositorio
    
    def ejecutar(
        self,
        cliente_id: Optional[int] = None,
        pagina: int = 1,
        tamaño: int = 10,
    ) -> tuple[list[Orden], int]:
        """
        Ejecuta el caso de uso de listar órdenes.
        
        Args:
            cliente_id: Filtrar por cliente (opcional)
            pagina: Número de página (default 1)
            tamaño: Tamaño de página (default 10)
        
        Returns:
            Tupla (lista de órdenes, total de registros)
        """
        if cliente_id is not None:
            ordenes = self.repositorio.listar(cliente_id=cliente_id)
            total = len(ordenes)
            # Paginar manualmente si no está implementado en repositorio
            inicio = (pagina - 1) * tamaño
            fin = inicio + tamaño
            return ordenes[inicio:fin], total
        
        return self.repositorio.listar_pagina(pagina, tamaño)
