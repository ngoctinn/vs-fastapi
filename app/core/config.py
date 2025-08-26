from dataclasses import dataclass
import os


@dataclass
class Settings:
    SECRET_KEY: str = os.getenv("SECRET_KEY", "CHANGE_ME_IN_PROD")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        # default to a local sqlite async DB for quick dev; switch to postgres in prod
        "sqlite+aiosqlite:///./dev.db",
    )


settings = Settings()
