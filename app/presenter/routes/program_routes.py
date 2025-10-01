from fastapi import APIRouter, Depends
from fastapi_pagination import Page

from app.data.services.program_service import ProgramService, get_program_service
from app.presenter.routes.auth_routes import get_current_user
from app.presenter.schemes.user import UserRead
from app.presenter.schemes.worship_program import WorshipProgramRead, WorshipProgramCreate, WorshipProgramWithItems, \
    WorshipProgramUpdate

program_router = APIRouter(prefix="/programs", tags=["programs"])


@program_router.post("/", response_model=WorshipProgramRead)
def create_worship_program(
        program: WorshipProgramCreate,
        service: ProgramService = Depends(get_program_service),
        current_user: UserRead = Depends(get_current_user)
):
    return service.create_program(program, current_user)


@program_router.get("/", response_model=Page[WorshipProgramRead])
def get_programs(
        service: ProgramService = Depends(get_program_service)
):
    return service.get_programs()

@program_router.get("/{program_id}", response_model=WorshipProgramWithItems)
def get_program(
        program_id: int,
        service: ProgramService = Depends(get_program_service)
):
    return service.get_program(program_id)


@program_router.delete("/{program_id}")
def delete_program(
        program_id: int,
        service: ProgramService = Depends(get_program_service)
):
    return service.delete_program(program_id)

@program_router.put("/{program_id}", response_model=WorshipProgramRead)
def update_program(
        program_id: int,
        program: WorshipProgramUpdate,
        service: ProgramService = Depends(get_program_service)
):
    return service.update_program(program_id, program)