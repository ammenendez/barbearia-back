from dataclasses import dataclass

TIPO_SERVICO_VALUES = ("barba", "cabelo", "bigode")


@dataclass(slots=True)
class Servico:
    id: int | None
    tipo: str
    nome: str
    descricao: str | None
    preco: float
    duracao_minutos: int
    ativo: bool = True
