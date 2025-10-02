from pydantic import BaseModel, Field

from app.data.models import MediaType

class ItemMediaCreate(BaseModel):
    type: MediaType| None = Field(default=MediaType.SONG)
    content: str | None = Field(default=None)
    item_id: int


class ItemMediaUpdate(BaseModel):
    type: MediaType | None = None
    content: str | None = Field(default=None)
    item_id: int | None = None


class ItemMediaRead(BaseModel):
    id: int
    type: MediaType
    content: str | None
    item_id: int
