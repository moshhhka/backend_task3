from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_host: str 
    db_port: str 
    db_user: str 
    db_pass: str 
    db_name: str 

    secret_key: str 
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    database_url: str = "sqlite:///./tasks.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

DB_URL = settings.database_url or (
    f"postgresql://{settings.db_user}:{settings.db_pass}@{settings.db_host}:{settings.db_port}/{settings.db_name}"
)
