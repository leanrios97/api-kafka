from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    kafka_bootstrap_servers: str = "127.0.0.1:9092"  # Usa 127.0.0.1 en lugar de localhost
    kafka_topic: str = "messages"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"