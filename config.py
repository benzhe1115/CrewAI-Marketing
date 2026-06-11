import os
from pathlib import Path
from functools import lru_cache

import appdirs


PROJECT_ROOT = Path(__file__).resolve().parent
LOCAL_DATA_DIR = PROJECT_ROOT / ".localdata"
LOCAL_DATA_DIR.mkdir(exist_ok=True)

os.environ["LOCALAPPDATA"] = str(LOCAL_DATA_DIR)
os.environ["APPDATA"] = str(LOCAL_DATA_DIR)
os.environ.setdefault("CREWAI_STORAGE_DIR", "CrewAIMarketing")


def _workspace_user_data_dir(
    appname=None, appauthor=None, version=None, roaming=False
) -> str:
    parts = [LOCAL_DATA_DIR]
    if appauthor:
        parts.append(str(appauthor))
    if appname:
        parts.append(str(appname))
    if version:
        parts.append(str(version))
    return str(Path(*parts))


appdirs.user_data_dir = _workspace_user_data_dir

try:
    from pydantic_settings import BaseSettings, SettingsConfigDict
except ImportError:  # pragma: no cover - kept for older local environments
    from pydantic import BaseSettings  # type: ignore

    SettingsConfigDict = dict  # type: ignore


class Settings(BaseSettings):
    LLM_TYPE: str = "openai"
    OPENAI_API_BASE: str = "https://api.minimax.chat/v1"
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL_NAME: str = "openai/MiniMax-M2.7"
    SERPER_API_KEY: str = ""
    PORT: int = 8012
    OLLAMA_API_BASE: str = "http://localhost:11434/v1"
    OLLAMA_MODEL_NAME: str = "llama3.1:latest"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
