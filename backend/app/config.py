from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="Todo App", alias="APP_NAME")
    debug: bool = Field(default=False, alias="DEBUG")
    database_url: str = Field(
        default="sqlite:///./todo.db", alias="DATABASE_URL"
    )

    model_config = {"env_file": ".env", "populate_by_name": True}


settings = Settings()
