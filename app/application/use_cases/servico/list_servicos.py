from app.domain.entities.servico import Servico
from app.domain.repositories.servico_repository import ServicoRepository


class ListServicosUseCase:
    def __init__(self, repository: ServicoRepository) -> None:
        self.repository = repository

    def execute(self) -> list[Servico]:
        return self.repository.list_all()

