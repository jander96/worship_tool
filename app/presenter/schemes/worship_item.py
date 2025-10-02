from pydantic import BaseModel, Field

from app.data.models import WorshipItemType
from app.presenter.schemes.item_media import ItemMediaCreate, ItemMediaRead
from app.presenter.schemes.user import UserRead


class WorshipItemCreate(BaseModel):
    title: str = Field(max_length=100)
    type: WorshipItemType | None = Field(default=WorshipItemType.SONG)
    priority: int | None = Field(default=None, ge=0)
    program_id: int = Field(...)


class WorshipItemUpdate(BaseModel):
    title: str|None = Field(default=None, max_length=100),
    type: WorshipItemType | None = None
    priority: int | None = Field(default=None, ge=0)
    is_done: bool| None = None


class WorshipItemRead(BaseModel):
    id: int
    title: str
    type: WorshipItemType | None = Field(default=WorshipItemType.SONG)
    priority: int | None = Field(default=None, ge=0)
    is_done: bool
    program_id: int
    executors: list[UserRead]
    media_items : list[ItemMediaRead]
    