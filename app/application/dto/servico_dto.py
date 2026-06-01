from pydantic import BaseModel, ConfigDict, Field


class ServicoBaseDTO(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    descricao: str | None = Field(default=None, max_length=500)
    preco: float = Field(gt=0)
    duracao_minutos: int = Field(gt=0)
    ativo: bool = True


class ServicoCreateDTO(ServicoBaseDTO):
    pass


class ServicoUpdateDTO(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=120)
    descricao: str | None = Field(default=None, max_length=500)
    preco: float | None = Field(default=None, gt=0)
    duracao_minutos: int | None = Field(default=None, gt=0)
    ativo: bool | None = None


class ServicoResponseDTO(ServicoBaseDTO):
    model_config = ConfigDict(from_attributes=True)

    id: int

