from app.domain.entities.servico import Servico
from app.domain.repositories.servico_repository import ServicoRepository


class GetServicoUseCase:
    def __init__(self, repository: ServicoRepository) -> None:
        self.repository = repository

    def execute(self, servico_id: int) -> Servico | None:
        return self.repository.get_by_id(servico_id)

