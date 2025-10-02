from fastapi import APIRouter, Depends, HTTPException, status, WebSocket, WebSocketException, WebSocketDisconnect, \
    BackgroundTasks
from fastapi_pagination import Page, paginate

from app.core.listener import manager
from app.data.services.program_item_service import ProgramItemService, get_program_item_service
from app.presenter.routes.auth_routes import get_current_user
from app.presenter.schemes.executor import ExecutorItem
from app.presenter.schemes.item_media import ItemMediaRead, ItemMediaCreate, ItemMediaUpdate
from app.presenter.schemes.user import UserRead
from app.presenter.schemes.worship_item import WorshipItemCreate, WorshipItemRead, WorshipItemUpdate

item_router = APIRouter(prefix="/items", tags=["worship_items"])


@item_router.post("/", response_model=WorshipItemRead, status_code=status.HTTP_201_CREATED)
def create_item(
        item: WorshipItemCreate,
        background_tasks: BackgroundTasks,
        current_user: UserRead = Depends(get_current_user),  # Replace with your user dependency
        service: ProgramItemService = Depends(get_program_item_service)
):
    result = service.create_item(item, current_user)
    background_tasks.add_task(service.notify_update, result.program_id)
    return  result


@item_router.get("/", response_model=Page[WorshipItemRead])
def get_items(service: ProgramItemService = Depends(get_program_item_service)):
    return service.get_items()


@item_router.get("/program/{program_id}", response_model=list[WorshipItemRead])
def get_items_by_program(program_id: int, service: ProgramItemService = Depends(get_program_item_service)):
    return service.get_items_by_program(program_id)


@item_router.websocket("/ws/{program_id}")
async def websocket_items(ws: WebSocket, program_id: int):
    await manager.connect(program_id, ws)
    try:
        while True:
            # Opcional: escuchar mensajes del cliente
            await ws.receive_text()
    except Exception:
        pass
    finally:
        manager.disconnect(program_id, ws)


@item_router.get("/{item_id}", response_model=WorshipItemRead)
def get_item(item_id: int, service: ProgramItemService = Depends(get_program_item_service)):
    return service.get_item(item_id)


@item_router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
        item_id: int,
        background_tasks: BackgroundTasks,
        service: ProgramItemService = Depends(get_program_item_service)
):
    result = service.delete_item(item_id)
    background_tasks.add_task(service.notify_update, result.program_id)


@item_router.put("/{item_id}", response_model=WorshipItemRead)
def update_item(
        item_id: int,
        item: WorshipItemUpdate,
        background_tasks: BackgroundTasks,
        service: ProgramItemService = Depends(get_program_item_service),
):
    result = service.update_item(item_id, item)
    background_tasks.add_task(service.notify_update, result.program_id)
    return result


@item_router.post("/executor")
async def add_executor_to_item(
        executor: ExecutorItem,
        background_tasks: BackgroundTasks,
        service: ProgramItemService = Depends(get_program_item_service),
):
    result = service.add_executor_to_item(executor.item_id, executor.user_id)
    background_tasks.add_task(service.notify_update, result.program_id)


@item_router.delete("/executor")
async def delete_executor_from_item(
        executor: ExecutorItem,
        background_tasks: BackgroundTasks,
        service: ProgramItemService = Depends(get_program_item_service),
):
    result = service.remove_executor_from_item(executor.item_id, executor.user_id)
    background_tasks.add_task(service.notify_update, result.program_id)

@item_router.post('/media', response_model=ItemMediaRead)
def add_media_to_item(
        media: ItemMediaCreate,
        service: ProgramItemService = Depends(get_program_item_service)
):
    return service.add_media_to_item(media)


@item_router.put('/media/{item_id}', response_model=ItemMediaRead)
def update_media_item(
        item_id: int,
        media: ItemMediaUpdate,
        service: ProgramItemService = Depends(get_program_item_service)
):
    return service.update_media_item(item_id,media)

@item_router.delete('/media/{item_id}')
def update_media_item(
        item_id: int,
        service: ProgramItemService = Depends(get_program_item_service)
):
    return service.delete_media_item(item_id)