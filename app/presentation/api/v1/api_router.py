from fastapi import APIRouter

from app.presentation.api.v1.routes.servico_routes import router as servico_router

api_router = APIRouter()
api_router.include_router(servico_router, prefix="/servicos", tags=["Servicos"])

