from app.application.dto.servico_dto import ServicoUpdateDTO
from app.domain.entities.servico import Servico
from app.domain.repositories.servico_repository import ServicoRepository


class UpdateServicoUseCase:
    def __init__(self, repository: ServicoRepository) -> None:
        self.repository = repository

    def execute(self, servico_id: int, data: ServicoUpdateDTO) -> Servico | None:
        current = self.repository.get_by_id(servico_id)
        if current is None:
            return None

        updated = Servico(
            id=servico_id,
            tipo=data.tipo if data.tipo is not None else current.tipo,
            nome=data.nome if data.nome is not None else current.nome,
            descricao=(
                data.descricao if data.descricao is not None else current.descricao
            ),
            preco=data.preco if data.preco is not None else current.preco,
            duracao_minutos=(
                data.duracao_minutos
                if data.duracao_minutos is not None
                else current.duracao_minutos
            ),
            ativo=data.ativo if data.ativo is not None else current.ativo,
        )
        return self.repository.update(updated)
