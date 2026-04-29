class Conversation:
    async def say(self, text: str) -> str:
        """
        Send a text message in the conversation and get the response.
        """
        raise NotImplementedError


class Client:
    async def process_text_input(self, text: str) -> str:
        """
        Process a text input and return the response.
        """
        raise NotImplementedError

    def create_conversation(self) -> Conversation:
        raise NotImplementedError


class ClientType:
    OPENAI = "openai"
    OPENROUTER = "openrouter"


def create_client(type=None) -> Client:
    if type is None:
        type = ClientType.OPENAI
    
    if type == ClientType.OPENAI:
        from .openai_client import OpenAiClient
        return OpenAiClient()
    elif type == ClientType.OPENROUTER:
        from .openrouter_client import OpenRouterClient
        return OpenRouterClient()
    else:
        raise ValueError(f"Unknown client type: {type}")
