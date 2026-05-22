"""Caso de uso: Crear una nueva orden."""

from src.dominio.orden import Orden, OrdenItem
from src.puertos.repositorio_orden import RepositorioOrdenPuerto
from src.puertos.notificador import NotificadorPuerto


class CrearOrdenUseCase:
    """Caso de uso para crear una nueva orden."""
    
    def __init__(self, repositorio: RepositorioOrdenPuerto, notificador: NotificadorPuerto):
        """
        Inicializa el caso de uso.
        
        Args:
            repositorio: Implementación del puerto de repositorio
            notificador: Implementación del puerto de notificador
        """
        self.repositorio = repositorio
        self.notificador = notificador
    
    def ejecutar(
        self,
        cliente_id: int,
        cliente_nombre: str,
        items: list[dict],
    ) -> int:
        """
        Ejecuta el caso de uso de crear orden.
        
        Args:
            cliente_id: ID del cliente
            cliente_nombre: Nombre del cliente
            items: Lista de items con producto_id, nombre, cantidad, precio_unitario
        
        Returns:
            ID de la orden creada
        
        Raises:
            ValueError: Si los datos no son válidos
        """
        # 1. Mapear items
        orden_items = [
            OrdenItem(
                producto_id=item["producto_id"],
                nombre_producto=item["nombre"],
                cantidad=item["cantidad"],
                precio_unitario=item["precio_unitario"],
            )
            for item in items
        ]
        
        # 2. Crear entidad de dominio
        orden = Orden(
            id=None,
            cliente_id=cliente_id,
            cliente_nombre=cliente_nombre,
            items=orden_items,
        )
        
        # 3. Validar reglas de negocio
        if not orden.es_valida():
            raise ValueError("Orden no válida: faltan datos requeridos")
        
        # 4. Persistir
        orden_id = self.repositorio.crear(orden)
        orden.id = orden_id
        
        # 5. Notificar
        self.notificador.notificar_orden_creada(orden)
        
        return orden_id
