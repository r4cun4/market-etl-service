# Market ETL Service

Microservicio ETL construido con FastAPI, siguiendo una arquitectura hexagonal, que se integra con la API de CoinGecko para obtener información de mercados de criptomonedas.

## Características

- API REST con FastAPI (`/api/ping` para healthcheck inicial).
- Arquitectura hexagonal: separación clara entre `core`, `domain`, `infrastructure` y `entrypoints`.
- Scheduler con APScheduler para ejecutar jobs ETL periódicos.
- Integración prevista con la API de CoinGecko.
- Gestión de dependencias con Poetry.

## Requisitos previos

- Python 3.10 o superior.
- [Poetry](https://python-poetry.org/docs/#installation) instalado en el sistema.

## Instalación

Desde la raíz del proyecto (`market-etl-service`):

```powershell
poetry install
```

Si usas variables de entorno (por ejemplo para configuración de base de datos o claves), crea un archivo `.env` en la raíz del proyecto.

## Ejecución del servicio

Activa el entorno de Poetry y arranca el servidor Uvicorn:

```powershell
poetry shell
uvicorn src.entrypoints.main:app --reload
```

Por defecto, la API quedará disponible en `http://127.0.0.1:8000`.

### Endpoints básicos

- `GET /api/ping` → Endpoint de prueba / healthcheck. Debe responder con:

	```json
	{ "message": "pong" }
	```

También puedes revisar la documentación interactiva generada por FastAPI en:

- Swagger UI: `http://127.0.0.1:8000/docs`
- Redoc: `http://127.0.0.1:8000/redoc`

## Scheduler y jobs ETL

El scheduler se inicializa automáticamente al levantar la aplicación, desde `src/entrypoints/main.py`, a través de la función `start_jobs` definida en `src/infrastructure/scheduler/jobs.py`.

Cuando definas tus tareas ETL, añádelas en `start_jobs` usando el scheduler de APScheduler, por ejemplo:

```python
_scheduler.add_job(sync_markets, "interval", minutes=5)
```

## Estructura del proyecto

Estructura simplificada de carpetas:

- `src/core` → Configuración y contenedor de dependencias.
- `src/domain` → Entidades de dominio, puertos y servicios.
- `src/infrastructure` → Implementaciones concretas (DB, repositorios, clientes externos, scheduler, etc.).
- `src/entrypoints` → Puntos de entrada (API FastAPI, main de la app, etc.).

## Migraciones de base de datos

El proyecto incluye configuración de Alembic en `alembic.ini` y `src/infrastructure/db/migrations`.

Comandos típicos (ejemplos, ajusta rutas según tu flujo):

```powershell
poetry run alembic revision -m "mensaje_de_migracion"
poetry run alembic upgrade head
```

## Desarrollo y pruebas

Para ejecutar el servidor de desarrollo rápidamente:

```powershell
poetry run uvicorn src.entrypoints.main:app --reload
```

Si más adelante agregas tests (por ejemplo con pytest), podrás ejecutarlos con:

```powershell
poetry run pytest
```

