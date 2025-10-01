import asyncio
from contextlib import asynccontextmanager
from sys import prefix

from fastapi import FastAPI
from fastapi_pagination import add_pagination

from app.data.db.session import init_db
from app.presenter.routes.program_item_routes import item_router
from app.presenter.routes.program_routes import program_router
from app.presenter.routes.user_routes import user_router
from app.presenter.routes.auth_routes import auth_router




@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Starting app 🚀🚀🚀')

    await init_db()

    yield

    print('Shutting down 💤💤💤')


app = FastAPI(title= 'Worship Tools Backend',lifespan=lifespan)
add_pagination(app)
app.include_router(user_router, prefix= '/api')
app.include_router(auth_router, prefix= '/api')
app.include_router(program_router, prefix= '/api')
app.include_router(item_router, prefix= '/api')