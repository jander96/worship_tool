from pydantic import BaseModel


class ExecutorItem(BaseModel):
    user_id: int
    item_id: int