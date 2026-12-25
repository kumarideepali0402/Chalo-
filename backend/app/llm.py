from langchain.chat_models import init_chat_model
from app.config import settings
from functools import lru_cache

@lru_cache
def _build(model_name: str):
    return init_chat_model(
        f"openai:{model_name}",
        base_url=settings.llm_base_url,
        api_key=settings.openai_api_key)

def get_cheap_llm():
    return _build(settings.llm_model)

def get_strong_llm():
   return _build(settings.llm_model_strong)