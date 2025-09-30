from enum import Enum
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship


from app.data.models.time_stamp import TimeStampModel

if TYPE_CHECKING:
    from app.data.models import WorshipItem

class MediaType(str, Enum):
    READING = "reading"
    SONG = "song"

class ItemMediaModel(TimeStampModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    type: MediaType = Field(MediaType.SONG, nullable=False)
    lyrics: str| None = Field(None, nullable=True)
    chords: str| None = Field(None, nullable=True)
    item_id: int = Field(foreign_key="worshipitem.id", nullable=True)
    worship_item: 'WorshipItem' = Relationship(back_populates='media_items')