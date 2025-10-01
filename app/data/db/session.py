import asyncio
import os
import re
import sys
from logging.config import fileConfig

import asyncpg
from alembic import context
from alembic.config import Config
from sqlalchemy import create_engine, text
from sqlmodel import SQLModel, Session
from app.environment import environment_settings


engine = create_engine(environment_settings.database_url, echo=True)

def get_session():
    with Session(engine) as session:
        yield session

async def init_db():
    SQLModel.metadata.create_all(engine)



def setup_alembic_cofig()-> Config:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    alembic_config = context.config
    alembic_config.set_main_option("sqlalchemy.url", environment_settings.database_url)
    if alembic_config.config_file_name is not None:
        fileConfig(alembic_config.config_file_name)

    return alembic_config
