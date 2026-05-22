"""Adaptador: Notificador por consola."""

import logging
from src.dominio.orden import Orden
from src.puertos.notificador import NotificadorPuerto


logger = logging.getLogger(__name__)


class NotificadorConsola(NotificadorPuerto):
    """Implementación de notificador que imprime en consola."""
    
    def notificar_orden_creada(self, orden: Orden) -> None:
        """Notifica la creación de una orden."""
        logger.info(f"📝 Orden #{orden.id} creada - Cliente: {orden.cliente_nombre}")
    
    def notificar_orden_confirmada(self, orden: Orden) -> None:
        """Notifica la confirmación de una orden."""
        logger.info(f"✅ Orden #{orden.id} confirmada - Total: ${orden.total}")
    
    def notificar_orden_enviada(self, orden: Orden) -> None:
        """Notifica el envío de una orden."""
        logger.info(f"🚚 Orden #{orden.id} enviada")
    
    def notificar_orden_entregada(self, orden: Orden) -> None:
        """Notifica la entrega de una orden."""
        logger.info(f"🎉 Orden #{orden.id} entregada al cliente {orden.cliente_nombre}")
    
    def notificar_orden_cancelada(self, orden: Orden) -> None:
        """Notifica la cancelación de una orden."""
        logger.warning(f"❌ Orden #{orden.id} cancelada")
