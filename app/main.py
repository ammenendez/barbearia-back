from fastapi import FastAPI

from app.presentation.api.v1.api_router import api_router


def create_app() -> FastAPI:
    app = FastAPI(title="Barbearia Back", version="0.1.0")
    app.include_router(api_router, prefix="/api/v1")

    @app.get("/health")
    def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()

