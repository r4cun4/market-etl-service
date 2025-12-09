from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.entrypoints.api.routes import router as api_router
from src.infrastructure.scheduler.jobs import start_jobs

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: iniciar jobs programados
    start_jobs()
    yield
    # Shutdown (opcional): si se necesita limpiar recursos
    # scheduler.shutdown()


def create_app() -> FastAPI:
      app = FastAPI(
            title="Market ETL Service",
            lifespan=lifespan
      )

      app.include_router(api_router, prefix="/api")
      
      return app

app = create_app()