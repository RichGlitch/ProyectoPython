"""Caso de uso: Cancelar una orden."""

from src.puertos.repositorio_orden import RepositorioOrdenPuerto
from src.puertos.notificador import NotificadorPuerto


class CancelarOrdenUseCase:
    """Caso de uso para cancelar una orden."""
    
    def __init__(self, repositorio: RepositorioOrdenPuerto, notificador: NotificadorPuerto):
        """
        Inicializa el caso de uso.
        
        Args:
            repositorio: Implementación del puerto de repositorio
            notificador: Implementación del puerto de notificador
        """
        self.repositorio = repositorio
        self.notificador = notificador
    
    def ejecutar(self, orden_id: int) -> None:
        """
        Ejecuta el caso de uso de cancelar orden.
        
        Args:
            orden_id: ID de la orden a cancelar
        
        Raises:
            ValueError: Si la orden no existe o no puede ser cancelada
        """
        # 1. Obtener la orden
        orden = self.repositorio.obtener(orden_id)
        if orden is None:
            raise ValueError(f"Orden {orden_id} no encontrada")
        
        # 2. Validar que pueda ser cancelada
        if not orden.puede_ser_cancelada():
            raise ValueError(
                f"Orden en estado {orden.estado.value} no puede ser cancelada"
            )
        
        # 3. Cancelar
        orden.cancelar()
        
        # 4. Notificar
        self.notificador.notificar_orden_cancelada(orden)
        
        # 5. Persistir
        if not self.repositorio.actualizar(orden):
            raise ValueError(f"Error al cancelar orden {orden_id}")
