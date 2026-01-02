from typing import Annotated
from workout_api.contrib.schemas import Baseschema
from pydantic import UUID4, Field


class CategoriaIn(Baseschema):
    nome: Annotated[str, Field(description='Nome da categoria', example='Scale', max_length=10)]

class CategoriaOut(CategoriaIn):
    id: Annotated[UUID4, Field(description='Identificador da Categoria')]