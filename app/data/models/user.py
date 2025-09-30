from enum import Enum
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship


from app.data.models.time_stamp import TimeStampModel
from app.data.models import ExecutorItemLink

if TYPE_CHECKING:
    from app.data.models import WorshipItem

class UserRole(str, Enum):
    WORSHIP_LEADER = "worship_leader"
    MUSICIAN = "musician"
    SINGER = "singer"
    PREACHER = "preacher"
    GENERAL_SUPPORT = "general_support"



class User(TimeStampModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    username: str  = Field(...)
    hashed_password: str = Field(...)
    name: str | None = Field(default=None, nullable=True)
    role: UserRole | None = Field(default=UserRole.GENERAL_SUPPORT, nullable=True)
    is_active: bool | None = Field(default=True, nullable=True)
    items: list['WorshipItem'] = Relationship(back_populates="executors", link_model=ExecutorItemLink)
