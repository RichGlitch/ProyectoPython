"""Caso de uso: Obtener una orden."""

from src.dominio.orden import Orden
from src.puertos.repositorio_orden import RepositorioOrdenPuerto


class ObtenerOrdenUseCase:
    """Caso de uso para obtener una orden existente."""
    
    def __init__(self, repositorio: RepositorioOrdenPuerto):
        """
        Inicializa el caso de uso.
        
        Args:
            repositorio: Implementación del puerto de repositorio
        """
        self.repositorio = repositorio
    
    def ejecutar(self, orden_id: int) -> Orden:
        """
        Ejecuta el caso de uso de obtener orden.
        
        Args:
            orden_id: ID de la orden a obtener
        
        Returns:
            La orden solicitada
        
        Raises:
            ValueError: Si la orden no existe
        """
        orden = self.repositorio.obtener(orden_id)
        if orden is None:
            raise ValueError(f"Orden {orden_id} no encontrada")
        return orden
