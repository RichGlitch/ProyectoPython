# Proyecto Final

## Descripción

Implementación de un servicio de gestión de órdenes con Python.

El proyecto demuestra:

- ✅ Separación clara de capas
- ✅ Puertos y adaptadores
- ✅ Casos de uso orquestados
- ✅ API FastAPI
- ✅ Pruebas unitarias, integración
- ✅ Containerización con Docker
- ✅ CI/CD con GitHub Actions

## Arquitectura

```

  API REST (FastAPI)
  Controladores (rutas_ordenes.py)

  Casos de Uso (aplicacion/)
  - CrearOrdenUseCase
  - ObtenerOrdenUseCase
  - ListarOrdenesUseCase
  - ActualizarOrdenUseCase
  - CancelarOrdenUseCase
  Puertos (Interfaces Protocol)
  - RepositorioOrdenPuerto
  - NotificadorPuerto
  Adaptadores (Implementaciones)
  - RepositorioOrdenMemoria (tests)
  - RepositorioOrdenSQLAlchemy (producción)
  - NotificadorConsola (desarrollo)
  - NotificadorMock (tests)
  Dominio (Reglas de Negocio Pura)
  - Orden (entidad)
  - OrdenItem (value object)
  - EstadoOrden (enum)

```

## Estructura del Proyecto

```
Proyecto/
 src/
    __init__.py
    dominio/                 # Capa de dominio
       __init__.py
       orden.py
    puertos/                 # Interfaces
       __init__.py
       repositorio_orden.py
       notificador.py
    adaptadores/             # Implementaciones
       __init__.py
       repositorio_memoria.py
       repositorio_sqlalchemy.py
       notificador_consola.py
       notificador_mock.py
    aplicacion/              # Casos de uso
       __init__.py
       crear_orden_use_case.py
       obtener_orden_use_case.py
       listar_ordenes_use_case.py
       actualizar_orden_use_case.py
       cancelar_orden_use_case.py
    api/                     # Capa de presentación
        __init__.py
        main.py
        rutas_ordenes.py
        esquemas.py
        inyector.py
 tests/                        # Pruebas
    __init__.py
    conftest.py
    test_dominio_orden.py    # Unit tests
    test_casos_uso.py         # Unit tests
    test_adaptadores.py       # Unit tests
    test_api_integracion.py   # Integration tests
 infra/                        # Infraestructura
    (placeholder)
 Dockerfile                    # Docker
 docker-compose.yml            # Orquestación
 pyproject.toml               # Configuración de proyecto
 .github/
    workflows/
        ci.yml               # CI/CD con GitHub Actions
 .gitignore
 README.md
 requirements.txt             # Dependencias

```

## Inicio Rápido

### Requisitos

- Python 3.11+
- Docker & Docker Compose
- pip o Poetry

### Instalación Local

```bash
# 1. Clonar o descargar el proyecto
cd Proyecto

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -e ".[dev]"

# 4. Ejecutar pruebas
pytest tests/ -v

# 5. Iniciar servidor
python -m uvicorn src.api.main:app --reload
```

### Instalación con Docker

```bash
# 1. Construir imagen
docker build -t orden-service .

# 2. Ejecutar contenedor
docker run -p 8000:8000 orden-service

# 3. O usar docker-compose
docker-compose up
```

## API Endpoints

### Crear Orden

```bash
POST /ordenes/
Content-Type: application/json

{
  "cliente_id": 1,
  "cliente_nombre": "Ruben Rocha",
  "items": [
    {
      "producto_id": 1,
      "nombre": "Pan Bimbo",
      "cantidad": 1,
      "precio_unitario": 59.99
    }
  ]
}
```

### Obtener Orden

```bash
GET /ordenes/{orden_id}
```

### Listar Órdenes

```bash
GET /ordenes/?pagina=1&tamaño=10&cliente_id=1
```

### Actualizar Estado

```bash
PATCH /ordenes/{orden_id}/estado
Content-Type: application/json

{
  "estado": "confirmada"
}
```

### Cancelar Orden

```bash
DELETE /ordenes/{orden_id}
```

## Estados de Orden

- **pendiente**
- **confirmada**
- **enviada**
- **entregada**
- **cancelada**

## Pruebas

### Ejecutar todas las pruebas

```bash
pytest tests/ -v
```

### Pruebas unitarias

```bash
pytest tests/test_dominio_orden.py -v
pytest tests/test_casos_uso.py -v
pytest tests/test_adaptadores.py -v
```

### Pruebas de integración

```bash
pytest tests/test_api_integracion.py -v
```

### Con cobertura

```bash
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html
```

## Calidad de Código

### Formateo (Black)

```bash
black src tests
```

### Linting (Ruff)

```bash
ruff check src tests
```

### Ordenamiento de imports (isort)

```bash
isort src tests
```

### Type checking (mypy)

```bash
mypy src --ignore-missing-imports
```

### Todo en uno

```bash
# Instalar pre-commit hooks
pre-commit install

# Ejecutar en cambios
git add .
git commit -m "message"
```

## Docker

### Build

```bash
docker build -t orden-service:1.0.0 .
```

### Run

```bash
docker run -p 8000:8000 orden-service:1.0.0
```

### Docker Compose

```bash
docker-compose up -d
docker-compose logs -f
docker-compose down
```
