from pydantic_settings import BaseSettings


class WorshipEnvironment(BaseSettings):
    database_url: str
    debug: bool
    jwt_secret: str

    class Config:
        env_file = '.env'


environment_settings = WorshipEnvironment()