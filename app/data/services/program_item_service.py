import asyncio

from fastapi import Depends, HTTPException
from fastapi_pagination import Page, paginate
from sqlalchemy.sql.functions import current_user
from sqlmodel import Session, select

from app.core.listener import manager
from app.data.db.session import get_session
from app.data.models import WorshipItem, ExecutorItemLink, ItemMediaModel
from app.presenter.schemes.item_media import ItemMediaCreate, ItemMediaRead, ItemMediaUpdate
from app.presenter.schemes.user import UserRead
from app.presenter.schemes.worship_item import WorshipItemCreate, WorshipItemRead, WorshipItemUpdate


class ProgramItemService:
    def __init__(self, session: Session):
        self.session: Session = session

    def _get_items_by_program(self, program_id: int):
        query = select(WorshipItem).where(WorshipItem.program_id == program_id)
        return self.session.exec(query).all()

    async def notify_update(self, program_id: int):
        items = self._get_items_by_program(program_id)
        payload = [WorshipItemRead.model_validate(i, from_attributes=True).model_dump() for i in items]
        await manager.broadcast(program_id, {"items": payload})

    def create_item(self, item: WorshipItemCreate, current_user: UserRead) -> WorshipItemRead:
        new_item = WorshipItem.model_validate(item, update={'author_id': current_user.id})
        self.session.add(new_item)
        self.session.commit()
        self.session.refresh(new_item)
        result = WorshipItemRead.model_validate(new_item, from_attributes=True)
        return result

    def get_items(self) -> Page[WorshipItemRead]:
        items = self.session.exec(select(WorshipItem)).all()
        return paginate(items)

    def get_items_by_program(self, program_id: int) -> list[WorshipItemRead]:
        query = select(WorshipItem).where(WorshipItem.program_id == program_id)
        items = self.session.exec(query).all()
        return [WorshipItemRead.model_validate(item, from_attributes=True) for item in items]

    def get_item(self, id: int) -> WorshipItemRead:
        item = self.session.get(WorshipItem, id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        return WorshipItemRead.model_validate(item, from_attributes=True)

    def delete_item(self, id: int)-> WorshipItemRead:
        item = self.session.get(WorshipItem, id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        self.session.delete(item)
        self.session.commit()
        return WorshipItemRead.model_validate(item, from_attributes=True)

    def update_item(self, id: int, item: WorshipItemUpdate) -> WorshipItemRead:
        entity = self.session.get(WorshipItem, id)
        if entity is None:
            raise HTTPException(status_code=404, detail="Program not found")
        updated = entity.sqlmodel_update(item.model_dump(exclude_unset=True))
        self.session.add(updated)
        self.session.commit()
        self.session.refresh(updated)
        return updated

    def add_executor_to_item(self, item_id: int, executor_id)-> WorshipItemRead:
        executor_item_link = ExecutorItemLink(executor_id=executor_id, item_id=item_id)
        self.session.add(executor_item_link)
        self.session.commit()
        item = self.session.get(WorshipItem, item_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        return WorshipItemRead.model_validate(item, from_attributes=True)

    def remove_executor_from_item(self, item_id: int, executor_id: int)-> WorshipItemRead:
        query = select(ExecutorItemLink).where(WorshipItem.executor_id == executor_id, WorshipItem.item_id == item_id)
        executor_item_link = self.session.exec(query).one_or_none()
        if executor_item_link is None:
            raise HTTPException(status_code=404, detail="Item not found")

        self.session.delete(executor_item_link)
        self.session.commit()
        item = self.session.get(WorshipItem, item_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        return WorshipItemRead.model_validate(item, from_attributes=True)

    def add_media_to_item(self, media: ItemMediaCreate)-> ItemMediaRead:
        entity = ItemMediaModel.model_validate(media, from_attributes=True)
        self.session.add(entity)
        self.session.commit()
        self.session.refresh(entity)
        return ItemMediaRead.model_validate(entity, from_attributes=True)

    def update_media_item(self,media_item_id: int, media: ItemMediaUpdate)-> ItemMediaRead:
        entity = self.session.get(ItemMediaModel, media_item_id)
        updated = entity.sqlmodel_update(media.model_dump(exclude_unset=True))
        self.session.add(updated)
        self.session.commit()
        self.session.refresh(updated)
        return ItemMediaRead.model_validate(updated, from_attributes=True)

    def delete_media_item(self,media_item_id: int):
        entity = self.session.get(ItemMediaModel, media_item_id)
        if entity is None:
            raise HTTPException(status_code=404, detail="Media item not found")
        self.session.delete(entity)
        self.session.commit()

def get_program_item_service(
        session: Session = Depends(get_session),
) -> ProgramItemService:
    return ProgramItemService(session)
