from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(ENV_FILE)


class Settings(BaseSettings):
    database_url: str
    openai_api_key: str
    langsmith_tracing: bool = True
    langsmith_api_key: str
    langsmith_project: str = "travelling-agent"
    model_config = SettingsConfigDict(env_file= ENV_FILE, extra="ignore")
    llm_base_url: str
    llm_model: str
    llm_model_strong: str
    


settings = Settings()