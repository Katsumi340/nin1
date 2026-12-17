from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    redis_url: str
    cache_ttl_seconds: int
    cache_task_key: str
    cache_categories_key: str
    allow_origins: list[str]

    # Указываем, откуда читать переменные
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
