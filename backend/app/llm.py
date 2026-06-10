import abc
from typing import List, Optional
from openai import OpenAI
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GROK_API_KEY: str
    GROK_BASE_URL: str = "https://api.x.ai/v1"
    GROK_MODEL: str = "grok-2-1212"

    class Config:
        env_file = ".env"

settings = Settings()

class LLMInterface(abc.ABC):
    @abc.abstractmethod
    async def generate_text(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        pass

class GrokLLM(LLMInterface):
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.GROK_API_KEY,
            base_url=settings.GROK_BASE_URL,
        )

    async def generate_text(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        try:
            response = self.client.chat.completions.create(
                model=settings.GROK_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ],
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"LLM Error: {str(e)}")

# Factory to get LLM instance
def get_llm() -> LLMInterface:
    return GrokLLM()
