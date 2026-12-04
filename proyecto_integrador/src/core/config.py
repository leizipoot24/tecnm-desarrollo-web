from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_SECRET_KEY = "development-only-key-change-before-deploy-32bytes-min"
INSECURE_SECRET_KEYS = {DEFAULT_SECRET_KEY, "replace-this-with-a-long-random-secret", "cambia-esta-clave"}


class Settings(BaseSettings):
    database_url: str = "sqlite:///./proyecto.db"
    secret_key: str = DEFAULT_SECRET_KEY
    access_token_minutes: int = 30
    cors_origins: str = "http://localhost:8000,http://127.0.0.1:8000"
    entorno: str = "dev"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @model_validator(mode="after")
    def require_deployment_secret(self):
        if self.entorno.lower() in {"prod", "production"} and (
            self.secret_key in INSECURE_SECRET_KEYS or len(self.secret_key) < 32
        ):
            raise ValueError("En producción, SECRET_KEY debe ser una clave aleatoria de al menos 32 caracteres.")
        return self

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


settings = Settings()
