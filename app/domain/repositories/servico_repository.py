from abc import ABC, abstractmethod

from app.domain.entities.servico import Servico


class ServicoRepository(ABC):
    @abstractmethod
    def create(self, servico: Servico) -> Servico:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, servico_id: int) -> Servico | None:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[Servico]:
        raise NotImplementedError

    @abstractmethod
    def update(self, servico: Servico) -> Servico:
        raise NotImplementedError

    @abstractmethod
    def delete(self, servico_id: int) -> None:
        raise NotImplementedError

