from app.application.dto.servico_dto import ServicoCreateDTO
from app.domain.entities.servico import Servico
from app.domain.repositories.servico_repository import ServicoRepository


class CreateServicoUseCase:
    def __init__(self, repository: ServicoRepository) -> None:
        self.repository = repository

    def execute(self, data: ServicoCreateDTO) -> Servico:
        servico = Servico(
            id=None,
            tipo=data.tipo,
            nome=data.nome,
            descricao=data.descricao,
            preco=data.preco,
            duracao_minutos=data.duracao_minutos,
            ativo=data.ativo,
        )
        return self.repository.create(servico)
