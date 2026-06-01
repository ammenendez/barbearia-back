from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.application.dto.servico_dto import (
    ServicoCreateDTO,
    ServicoResponseDTO,
    ServicoUpdateDTO,
)
from app.application.use_cases.servico.create_servico import CreateServicoUseCase
from app.application.use_cases.servico.delete_servico import DeleteServicoUseCase
from app.application.use_cases.servico.get_servico import GetServicoUseCase
from app.application.use_cases.servico.list_servicos import ListServicosUseCase
from app.application.use_cases.servico.update_servico import UpdateServicoUseCase
from app.core.database import get_db
from app.infrastructure.database.repositories.servico_repository_impl import (
    ServicoRepositoryImpl,
)

router = APIRouter()


def get_repository(db: Session = Depends(get_db)) -> ServicoRepositoryImpl:
    return ServicoRepositoryImpl(db)


@router.post("", response_model=ServicoResponseDTO, status_code=status.HTTP_201_CREATED)
def create_servico(
    payload: ServicoCreateDTO,
    repository: ServicoRepositoryImpl = Depends(get_repository),
) -> ServicoResponseDTO:
    use_case = CreateServicoUseCase(repository)
    servico = use_case.execute(payload)
    return ServicoResponseDTO.model_validate(servico)


@router.get("/{servico_id}", response_model=ServicoResponseDTO)
def get_servico(
    servico_id: int,
    repository: ServicoRepositoryImpl = Depends(get_repository),
) -> ServicoResponseDTO:
    servico = GetServicoUseCase(repository).execute(servico_id)
    if servico is None:
        raise HTTPException(status_code=404, detail="Servico nao encontrado")
    return ServicoResponseDTO.model_validate(servico)


@router.get("", response_model=list[ServicoResponseDTO])
def list_servicos(
    repository: ServicoRepositoryImpl = Depends(get_repository),
) -> list[ServicoResponseDTO]:
    servicos = ListServicosUseCase(repository).execute()
    return [ServicoResponseDTO.model_validate(servico) for servico in servicos]


@router.put("/{servico_id}", response_model=ServicoResponseDTO)
def update_servico(
    servico_id: int,
    payload: ServicoUpdateDTO,
    repository: ServicoRepositoryImpl = Depends(get_repository),
) -> ServicoResponseDTO:
    servico = UpdateServicoUseCase(repository).execute(servico_id, payload)
    if servico is None:
        raise HTTPException(status_code=404, detail="Servico nao encontrado")
    return ServicoResponseDTO.model_validate(servico)


@router.delete("/{servico_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_servico(
    servico_id: int,
    repository: ServicoRepositoryImpl = Depends(get_repository),
) -> None:
    DeleteServicoUseCase(repository).execute(servico_id)

