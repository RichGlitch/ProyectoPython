from typing import Protocol
from src.dominio.orden import Orden


class NotificadorPuerto(Protocol):
    """Puerto para enviar notificaciones."""
    
    def notificar_orden_creada(self, orden: Orden) -> None:
        """Notifica la creación de una orden."""
        ...
    
    def notificar_orden_confirmada(self, orden: Orden) -> None:
        """Notifica la confirmación de una orden."""
        ...
    
    def notificar_orden_enviada(self, orden: Orden) -> None:
        """Notifica el envío de una orden."""
        ...
    
    def notificar_orden_entregada(self, orden: Orden) -> None:
        """Notifica la entrega de una orden."""
        ...
    
    def notificar_orden_cancelada(self, orden: Orden) -> None:
        """Notifica la cancelación de una orden."""
        ...
