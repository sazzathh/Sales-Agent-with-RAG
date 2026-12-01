
from functools import lru_cache

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.integrations.llm.base import LLMProvider
from app.integrations.llm.gemini import GeminiProvider
from typing import Annotated, TypeAlias

@lru_cache
def get_llm_provider()->LLMProvider:
	settings: Settings = get_settings()
	return GeminiProvider(
		api_key=settings.GEMINI_API_KEY.get_secret_value(),
		model=settings.GEMINI_MODEL
	)

LLMDep: TypeAlias = Annotated[LLMProvider, Depends(dependency=get_llm_provider)]