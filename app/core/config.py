from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    allow_origins: list[str]

    # Указываем, откуда читать переменные
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
