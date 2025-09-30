from sqlmodel import SQLModel, Field


class ExecutorItemLink(SQLModel, table=True):

    id: int| None = Field(default=None,primary_key=True)
    executor_id: int = Field(foreign_key="user.id")
    item_id: int = Field(foreign_key="worshipitem.id")