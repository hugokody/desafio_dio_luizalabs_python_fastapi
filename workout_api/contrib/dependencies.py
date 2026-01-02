from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from workout_api.configs.datebase import get_session


DataBaseDependency = Annotated[AsyncSession, Depends(get_session)]