from .openai_client import OpenAiClient, OpenAiConversation, DEFAULT_MODEL
from openai import AsyncOpenAI
from .client import Client, Conversation
from .log import dbg, inf
import os


DEFAULT_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_API_KEY_VARNAME = "OPENROUTER_API_KEY"


class OpenRouterClient(OpenAiClient):
    def __init__(self, **kwargs):
        kwargs.setdefault("base_url", DEFAULT_BASE_URL)
        kwargs.setdefault("api_key", os.getenv(DEFAULT_API_KEY_VARNAME))
        kwargs.setdefault("model", f"openai/{DEFAULT_MODEL}")
        super().__init__(**kwargs)

    def create_conversation(self) -> "OpenRouterConversation":
        return OpenRouterConversation(self.client, self._kwargs)


class OpenRouterConversation(Conversation):
    def __init__(self, client: AsyncOpenAI, kwargs: dict):
        self.client = client
        self._create_response_kwargs = kwargs
        self._history = []

    async def say(self, text: str) -> str:
        self._history.append({"role": "user", "content": text})
        response = await self.client.responses.create(
            input=self._history,
            **self._create_response_kwargs,
        )

        dbg("Response: %r", response)
        dbg("RESP: id='%s'", response.id)
        self._history.append({"role": "assistant", "content": response.output_text})

        return response.output_text


