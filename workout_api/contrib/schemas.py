from typing import Annotated
from datetime import datetime
from pydantic import UUID4, BaseModel, Field


class Baseschema(BaseModel):
    class Config:
        extra = 'forbid'
        from_attributes = True

class OutMixin(Baseschema):
    id: Annotated[UUID4, Field(description='Identificador')]
    created_at: Annotated[datetime, Field(description='data de criacao')]

    