"""Caso de uso: Actualizar estado de una orden."""

from src.dominio.orden import Orden, EstadoOrden
from src.puertos.repositorio_orden import RepositorioOrdenPuerto
from src.puertos.notificador import NotificadorPuerto


class ActualizarOrdenUseCase:
    """Caso de uso para actualizar el estado de una orden."""
    
    def __init__(self, repositorio: RepositorioOrdenPuerto, notificador: NotificadorPuerto):
        """
        Inicializa el caso de uso.
        
        Args:
            repositorio: Implementación del puerto de repositorio
            notificador: Implementación del puerto de notificador
        """
        self.repositorio = repositorio
        self.notificador = notificador
    
    def ejecutar(self, orden_id: int, nuevo_estado: str) -> None:
        """
        Ejecuta el caso de uso de actualizar orden.
        
        Args:
            orden_id: ID de la orden
            nuevo_estado: Nuevo estado (pendiente, confirmada, enviada, entregada, cancelada)
        
        Raises:
            ValueError: Si la orden no existe o transición de estado no es válida
        """
        # 1. Obtener la orden
        orden = self.repositorio.obtener(orden_id)
        if orden is None:
            raise ValueError(f"Orden {orden_id} no encontrada")
        
        # 2. Validar y transicionar estado
        estado = EstadoOrden(nuevo_estado)
        
        try:
            if estado == EstadoOrden.CONFIRMADA:
                orden.confirmar()
                self.notificador.notificar_orden_confirmada(orden)
            elif estado == EstadoOrden.ENVIADA:
                orden.enviar()
                self.notificador.notificar_orden_enviada(orden)
            elif estado == EstadoOrden.ENTREGADA:
                orden.entregar()
                self.notificador.notificar_orden_entregada(orden)
            elif estado == EstadoOrden.CANCELADA:
                orden.cancelar()
                self.notificador.notificar_orden_cancelada(orden)
        except ValueError as e:
            raise ValueError(f"No se puede cambiar estado: {str(e)}")
        
        # 3. Persistir cambios
        if not self.repositorio.actualizar(orden):
            raise ValueError(f"Error al actualizar orden {orden_id}")
