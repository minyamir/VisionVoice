from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "VisionVoice-AI"
    APP_VERSION: str = "1.0.0"

    MONGO_URI: str
    DATABASE_NAME: str

    LOG_LEVEL: str = "INFO"

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()