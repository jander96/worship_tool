from datetime import datetime
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship

from app.data.models.time_stamp import TimeStampModel

if TYPE_CHECKING:
    from app.data.models.worship_item import WorshipItem


class WorshipProgram(TimeStampModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str | None = Field(default=None, nullable=True)
    description: str | None = Field(default=None, nullable=True)
    date: datetime | None = Field(default=None, nullable=True)
    author_id: int | None = Field(default=None, nullable=True, foreign_key="user.id")
    is_live: bool | None = Field(default=False, nullable=True)
    items: list['WorshipItem'] | None = Relationship(back_populates="program")