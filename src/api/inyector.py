"""Inyector de dependencias para la API."""

from functools import lru_cache
from src.adaptadores import (
    RepositorioOrdenMemoria,
    NotificadorConsola,
)
from src.aplicacion import (
    CrearOrdenUseCase,
    ObtenerOrdenUseCase,
    ListarOrdenesUseCase,
    ActualizarOrdenUseCase,
    CancelarOrdenUseCase,
)


class Inyector:
    """Inyector de dependencias para casos de uso."""
    
    def __init__(self):
        # Inicializar adaptadores (en memoria por defecto)
        self._repositorio = RepositorioOrdenMemoria()
        self._notificador = NotificadorConsola()
    
    @property
    def crear_orden_use_case(self) -> CrearOrdenUseCase:
        """Caso de uso: Crear orden."""
        return CrearOrdenUseCase(self._repositorio, self._notificador)
    
    @property
    def obtener_orden_use_case(self) -> ObtenerOrdenUseCase:
        """Caso de uso: Obtener orden."""
        return ObtenerOrdenUseCase(self._repositorio)
    
    @property
    def listar_ordenes_use_case(self) -> ListarOrdenesUseCase:
        """Caso de uso: Listar órdenes."""
        return ListarOrdenesUseCase(self._repositorio)
    
    @property
    def actualizar_orden_use_case(self) -> ActualizarOrdenUseCase:
        """Caso de uso: Actualizar orden."""
        return ActualizarOrdenUseCase(self._repositorio, self._notificador)
    
    @property
    def cancelar_orden_use_case(self) -> CancelarOrdenUseCase:
        """Caso de uso: Cancelar orden."""
        return CancelarOrdenUseCase(self._repositorio, self._notificador)


@lru_cache(maxsize=1)
def obtener_inyector() -> Inyector:
    """Obtiene la instancia singleton del inyector."""
    return Inyector()
