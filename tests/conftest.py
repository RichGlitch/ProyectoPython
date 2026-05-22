"""Fixture compartida para tests."""

import pytest
import sys
from pathlib import Path

# Agregar src al path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


@pytest.fixture(autouse=True)
def reset_inyector():
    """Reset del inyector entre tests."""
    from src.api.inyector import Inyector
    yield
    # Limpiar cache del inyector
    import src.api.inyector as iny_module
    if hasattr(iny_module, 'obtener_inyector'):
        iny_module.obtener_inyector.cache_clear()
