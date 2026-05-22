"""Adaptador: Repositorio en memoria para pruebas."""

from typing import List, Optional
from src.dominio.orden import Orden
from src.puertos.repositorio_orden import RepositorioOrdenPuerto


class RepositorioOrdenMemoria(RepositorioOrdenPuerto):
    """Implementación de repositorio en memoria para pruebas."""
    
    def __init__(self):
        self._ordenes: dict[int, Orden] = {}
        self._id_contador = 1
    
    def obtener(self, orden_id: int) -> Optional[Orden]:
        """Obtiene una orden por ID."""
        return self._ordenes.get(orden_id)
    
    def listar(self, cliente_id: Optional[int] = None) -> List[Orden]:
        """Lista todas las órdenes o filtra por cliente."""
        ordenes = list(self._ordenes.values())
        if cliente_id is not None:
            ordenes = [o for o in ordenes if o.cliente_id == cliente_id]
        return ordenes
    
    def listar_pagina(self, pagina: int = 1, tamaño: int = 10) -> tuple[List[Orden], int]:
        """Lista órdenes con paginación."""
        todas = list(self._ordenes.values())
        total = len(todas)
        inicio = (pagina - 1) * tamaño
        fin = inicio + tamaño
        return todas[inicio:fin], total
    
    def crear(self, orden: Orden) -> int:
        """Crea una nueva orden."""
        orden_id = self._id_contador
        orden.id = orden_id
        self._ordenes[orden_id] = orden
        self._id_contador += 1
        return orden_id
    
    def actualizar(self, orden: Orden) -> bool:
        """Actualiza una orden existente."""
        if orden.id is None or orden.id not in self._ordenes:
            return False
        self._ordenes[orden.id] = orden
        return True
    
    def eliminar(self, orden_id: int) -> bool:
        """Elimina una orden."""
        if orden_id in self._ordenes:
            del self._ordenes[orden_id]
            return True
        return False
    
    def contar_por_cliente(self, cliente_id: int) -> int:
        """Cuenta órdenes de un cliente."""
        return len([o for o in self._ordenes.values() if o.cliente_id == cliente_id])
