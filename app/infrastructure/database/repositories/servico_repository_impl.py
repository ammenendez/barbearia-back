from sqlalchemy.orm import Session

from app.domain.entities.servico import Servico
from app.domain.repositories.servico_repository import ServicoRepository
from app.infrastructure.database.models.servico_model import ServicoModel


class ServicoRepositoryImpl(ServicoRepository):
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, servico: Servico) -> Servico:
        model = ServicoModel(
            tipo=servico.tipo,
            nome=servico.nome,
            descricao=servico.descricao,
            preco=servico.preco,
            duracao_minutos=servico.duracao_minutos,
            ativo=servico.ativo,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_entity(model)

    def get_by_id(self, servico_id: int) -> Servico | None:
        model = self.db.get(ServicoModel, servico_id)
        return self._to_entity(model) if model else None

    def list_all(self) -> list[Servico]:
        models = self.db.query(ServicoModel).order_by(ServicoModel.id.asc()).all()
        return [self._to_entity(model) for model in models]

    def update(self, servico: Servico) -> Servico:
        model = self.db.get(ServicoModel, servico.id)
        if model is None:
            raise ValueError("Servico nao encontrado")

        model.nome = servico.nome
        model.tipo = servico.tipo
        model.descricao = servico.descricao
        model.preco = servico.preco
        model.duracao_minutos = servico.duracao_minutos
        model.ativo = servico.ativo
        self.db.commit()
        self.db.refresh(model)
        return self._to_entity(model)

    def delete(self, servico_id: int) -> None:
        model = self.db.get(ServicoModel, servico_id)
        if model is None:
            return
        self.db.delete(model)
        self.db.commit()

    def _to_entity(self, model: ServicoModel) -> Servico:
        return Servico(
            id=model.id,
            tipo=model.tipo,
            nome=model.nome,
            descricao=model.descricao,
            preco=model.preco,
            duracao_minutos=model.duracao_minutos,
            ativo=model.ativo,
        )
