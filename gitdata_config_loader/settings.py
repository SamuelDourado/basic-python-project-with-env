from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import HttpUrl, SecretStr

class Settings(BaseSettings):
    datasource_url: HttpUrl
    username: str
    password: SecretStr
    table: str
    verbose: bool = False

    model_config = SettingsConfigDict(
        env_prefix="APP_",
        env_file=".env",
        extra="ignore",
    )
