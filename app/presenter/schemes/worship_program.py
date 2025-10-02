from datetime import datetime

from pydantic import BaseModel, Field

from app.presenter.schemes.user import UserRead
from app.presenter.schemes.worship_item import WorshipItemRead


class WorshipProgramBase(BaseModel):
    title: str | None = None
    description: str | None = Field(default=None, max_length= 250)
    date: datetime | None = None


class WorshipProgramCreate(WorshipProgramBase):
    pass

class WorshipProgramUpdate(WorshipProgramBase):
    pass
    is_live: bool | None = None

class WorshipProgramRead(WorshipProgramBase):
    id: int
    is_live: bool
    created_at: datetime
    updated_at: datetime

class WorshipProgramWithItems(WorshipProgramRead):
    items: list[WorshipItemRead]
