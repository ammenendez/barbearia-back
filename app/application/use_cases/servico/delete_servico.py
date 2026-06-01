from app.domain.repositories.servico_repository import ServicoRepository


class DeleteServicoUseCase:
    def __init__(self, repository: ServicoRepository) -> None:
        self.repository = repository

    def execute(self, servico_id: int) -> None:
        self.repository.delete(servico_id)

