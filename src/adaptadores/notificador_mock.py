"""Adaptador: Notificador mock para pruebas."""

from src.dominio.orden import Orden
from src.puertos.notificador import NotificadorPuerto


class NotificadorMock(NotificadorPuerto):
    """Implementación mock de notificador para pruebas."""
    
    def __init__(self):
        self.historial: list[tuple[str, Orden]] = []
    
    def notificar_orden_creada(self, orden: Orden) -> None:
        """Registra notificación de creación."""
        self.historial.append(("creada", orden))
    
    def notificar_orden_confirmada(self, orden: Orden) -> None:
        """Registra notificación de confirmación."""
        self.historial.append(("confirmada", orden))
    
    def notificar_orden_enviada(self, orden: Orden) -> None:
        """Registra notificación de envío."""
        self.historial.append(("enviada", orden))
    
    def notificar_orden_entregada(self, orden: Orden) -> None:
        """Registra notificación de entrega."""
        self.historial.append(("entregada", orden))
    
    def notificar_orden_cancelada(self, orden: Orden) -> None:
        """Registra notificación de cancelación."""
        self.historial.append(("cancelada", orden))
    
    def limpiar_historial(self) -> None:
        """Limpia el historial de notificaciones."""
        self.historial.clear()
    
    def obtener_eventos(self, evento: str) -> list[Orden]:
        """Retorna todas las órdenes de un tipo de evento."""
        return [orden for tipo, orden in self.historial if tipo == evento]
