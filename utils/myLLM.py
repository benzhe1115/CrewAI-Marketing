from config import settings
from crewai import LLM


def init_llm() -> LLM:
    llm_type = settings.LLM_TYPE.lower().strip()

    if llm_type == "ollama":
        return LLM(
            model=f"ollama/{settings.OLLAMA_MODEL_NAME}",
            base_url=settings.OLLAMA_API_BASE,
        )

    return LLM(
        model=settings.OPENAI_MODEL_NAME,
        api_key=settings.OPENAI_API_KEY,
        base_url=settings.OPENAI_API_BASE,
    )
