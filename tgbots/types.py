from dataclasses import dataclass
from typing import AsyncIterator, Any, Optional


@dataclass
class BotConfig:
    bot_token: str
    bot_name: str
    bot_username: str

    # ai_client_type: str
    # instructions: str = None


@dataclass
class Message:
    text: str

    src_message: Optional[Any] = None  # original message object from messenger's library, e.g. aiogram.types.Message for Telegram.
    response_to: Optional[Any] = None  # message, that this message is a response to.
    ...


class CommunicationPeer:
    async def receive(self) -> AsyncIterator[Message]:
        """
        Receive messages from the peer. This is an async generator that yields Message objects.
        """
        raise NotImplementedError
    
    async def send(self, message: Message) -> None:
        """
        Send a message to the peer.
        """
        raise NotImplementedError
