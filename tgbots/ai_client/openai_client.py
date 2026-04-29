from .client import Client, Conversation
from openai import AsyncOpenAI
from openai.types.responses import Response
from .log import dbg, inf


DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_INSTRUCTIONS = "Always answer as 18-century Russian lord, in russian language. Very short."


class OpenAiClient(Client):
    def __init__(self, *, model=None, **kwargs):
        kwargs.setdefault("max_retries", 0)
        
        dbg("Initializing OpenAI client with kwargs: %s", kwargs)
        self.client = AsyncOpenAI(**kwargs)

        self._kwargs = dict(
            model=(model or DEFAULT_MODEL),
            instructions=DEFAULT_INSTRUCTIONS,
        )
        dbg("Default response kwargs: %s", self._kwargs)

    async def process_text_input(self, text: str):
        response = await self.client.responses.create(
            **self._kwargs,
            input=text,
        )
        return response.output_text

    def create_conversation(self, previous_response_id: str = None) -> "OpenAiConversation":
        return OpenAiConversation(self.client, previous_response_id)


class OpenAiConversation(Conversation):
    def __init__(self, client: AsyncOpenAI, previous_response_id: str = None):
        self.client = client
        self.previous_response_id = previous_response_id
        self._kwargs = dict(
            model=DEFAULT_MODEL,
            instructions=DEFAULT_INSTRUCTIONS,
        )

    async def say(self, text: str) -> str:
        response = await self.client.responses.create(
            input=text,
            **self._kwargs,
            previous_response_id=self.previous_response_id,
        )
        dbg("RESP: id='%s'", response.id)
        self.previous_response_id = response.id
        return response.output_text
