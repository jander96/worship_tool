from fastapi import Depends, HTTPException
from fastapi_pagination import Page
from fastapi_pagination import paginate
from sqlmodel import Session, select

from app.data.db.session import get_session
from app.data.models import WorshipProgram
from app.presenter.schemes.user import UserRead
from app.presenter.schemes.worship_program import WorshipProgramCreate, WorshipProgramRead, WorshipProgramWithItems, \
    WorshipProgramUpdate


class ProgramService:
    def __init__(self, session: Session):
        self.session: Session = session

    def create_program(self, program: WorshipProgramCreate, current_user: UserRead)-> WorshipProgramRead:
        new_program = WorshipProgram.model_validate(program, update={'author_id': current_user.id})
        self.session.add(new_program)
        self.session.commit()
        self.session.refresh(new_program)
        result =  WorshipProgramRead.model_validate(new_program, from_attributes=True)
        return result

    def get_programs(self)->Page[WorshipProgramRead]:
        programs = self.session.exec(select(WorshipProgram)).all()
        return  paginate(programs)

    def get_program(self, id: int)->WorshipProgramWithItems:
        result =  self.session.get(WorshipProgram, id)
        if result is None:
            raise HTTPException(status_code=404, detail="Program not found")
        return  WorshipProgramWithItems.model_validate(result, from_attributes=True)

    def delete_program(self, id: int):
        result =  self.session.get(WorshipProgram, id)
        if result is None:
            raise HTTPException(status_code=404, detail="Program not found")
        self.session.delete(result)
        self.session.commit()

    def update_program(self, id: int, program: WorshipProgramUpdate) -> WorshipProgramRead:
        entity =  self.session.get(WorshipProgram, id)
        if entity is None:
            raise HTTPException(status_code=404, detail="Program not found")
        updated = entity.sqlmodel_update(program.model_dump(exclude_unset=True))
        self.session.add(updated)
        self.session.commit()
        self.session.refresh(updated)
        return updated



def get_program_service(
        session: Session = Depends(get_session),
) -> ProgramService:
    return ProgramService(session)
