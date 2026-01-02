from typing import Annotated, Optional
from pydantic import BaseModel, Field, PositiveFloat

from workout_api import centro_treinamento
from workout_api.categorias.schemas import CategoriaIn
from workout_api.centro_treinamento.schemas import CentroTreinamentoAtleta
from workout_api.contrib.schemas import Baseschema
from workout_api.contrib.schemas import OutMixin
from datetime import datetime

class Atleta(Baseschema):
    nome: Annotated[str, Field(description='Nome do Atleta', example='Joao', max_length=50)]
    cpf: Annotated[str, Field(description='CPF do Atleta', example='12345678900', max_length=11)]
    idade: Annotated[int, Field(description='Idade do Atleta', example=25)]
    peso: Annotated[PositiveFloat, Field(description='Peso do Atleta', example=75.5)]
    altura: Annotated[PositiveFloat, Field(description='Altura do Atleta', example=1.70)]
    sexo: Annotated[str, Field(description='Sexo do Atleta', example='M', max_length=1)]
    categoria: Annotated[CategoriaIn, Field(description='Categoria do Atleta')]
    centro_treinamento: Annotated[CentroTreinamentoAtleta, Field(description='Centro de treinamento  do Atleta')]


class AtletaIn(Atleta):
    pass

class AtletaOut(Atleta, OutMixin):
    pass

class AtletaUpdate(Baseschema):
    nome: Annotated[Optional[str], Field(None, description='Nome do Atleta', example='Joao', max_length=50)]
    idade: Annotated[Optional[int], Field(None, description='Idade do Atleta', example=25)]

class AtletaResumo(BaseModel):
    nome: str = Field(description='Nome do atleta')
    centro_treinamento: str = Field(description='Nome do centro de treinamento')
    categoria: str = Field(description='Nome da categoria')

    class Config:
        from_attributes = True