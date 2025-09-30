from enum import Enum
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship


from app.data.models.time_stamp import TimeStampModel
from app.data.models import User, ExecutorItemLink,User, ItemMediaModel

if TYPE_CHECKING:
    from app.data.models.worship_program import WorshipProgram

class WorshipItemType(str, Enum):
    SONG = "song"
    SCRIPTURE_READING = "scripture_reading"
    PRAYER = "prayer"
    PREACHING = "preaching"
    TESTIMONY = "testimony"
    DANCE = "dance"  #
    COMMUNION = "holy_communion"
    OFFERING = "offering"
    ANNOUNCEMENTS = "announcements"
    WELCOME = "welcome"
    CLOSING = "closing"

class WorshipItem(TimeStampModel, table= True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(...)
    type: WorshipItemType = Field(default=WorshipItemType.SONG)
    priority: int| None = Field(default=None, nullable=True, ge=0)
    is_done: bool = Field(default=False, nullable=False)
    program_id: int = Field(foreign_key="worshipprogram.id", nullable=True)
    author_id: int = Field(foreign_key="user.id")
    program: 'WorshipProgram' = Relationship(back_populates='items')
    executors: list['User'] = Relationship(back_populates='items', link_model=ExecutorItemLink)
    media_items: list['ItemMediaModel'] = Relationship(back_populates='worship_item')