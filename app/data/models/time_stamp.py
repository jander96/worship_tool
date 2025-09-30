from datetime import datetime, timezone

from sqlmodel import SQLModel, Field


class TimeStampModel(SQLModel):
    created_at: datetime = Field(default_factory= lambda : datetime.now(timezone.utc), nullable=False)
    updated_at: datetime = Field(default_factory=lambda : datetime.now(timezone.utc), nullable=False)