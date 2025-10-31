"""기본 에이전트 클래스"""

import logging
from langchain_community.llms import Ollama
from app.config import settings

logger = logging.getLogger(__name__)


class BasePersonaAgent:
    def __init__(self, name: str, emoji: str, role: str, focus: str, system_prompt: str):
        self.name = name
        self.emoji = emoji
        self.role = role
        self.focus = focus
        self.system_prompt = system_prompt
        self.llm = Ollama(
            base_url=settings.ollama_base_url,
            model=settings.ollama_model,
            temperature=settings.temperature,
        )
        logger.info(f"{self.emoji} {self.role} agent initialized")

    def generate_prompt(self, topic: str) -> str:
        full_prompt = f"{self.system_prompt}\n\nUser: Create an image generation prompt for this topic: {topic}\n\nAssistant:"
        try:
            response = self.llm.invoke(full_prompt)
            return response.strip()
        except Exception as e:
            logger.error(f"Error in {self.role}: {e}")
            return f"[Error: {str(e)}]"
