from dataclasses import dataclass


@dataclass(slots=True)
class Servico:
    id: int | None
    nome: str
    descricao: str | None
    preco: float
    duracao_minutos: int
    ativo: bool = True

