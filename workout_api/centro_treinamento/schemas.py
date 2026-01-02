from doctest import Example
from typing import Annotated
from workout_api.contrib.schemas import Baseschema
from pydantic import Field, UUID4


class CentroTreinamentoIn(Baseschema):
    nome: Annotated[str, Field(description='Nome do centro de treinamento', example='CT King', max_length=20)]
    endereco: Annotated[str, Field(description='Endereco do centro de treinamento', example='Rua X, 002', max_length=60)]
    proprietario: Annotated[str, Field(description='Proprietario do centro de treinamento', example='Marcos', max_length=30)]

class CentroTreinamentoAtleta(Baseschema):
    nome: Annotated[str, Field(description='Nome do Centro de Treinamento', example='CTKing', max_length=20)]

class CentroTreinamentoOut(CentroTreinamentoIn):
    id: Annotated[UUID4, Field(description="Identificador do Centro de Treinamento")]