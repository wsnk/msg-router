import asyncio
from .client import Client, Conversation
from ..types import CommunicationPeer, Message, AsyncIterator


class AiCommunicationPeer(CommunicationPeer):
    def __init__(self, ai_client: Client):
        super().__init__()
        self.ai_client = ai_client
        self.conversations = self.ai_client.create_conversation()
        self.rcv_queue = asyncio.Queue()
    
    async def receive(self) -> AsyncIterator[Message]:
        while True:
            msg = await self.rcv_queue.get()
            yield msg

    async def send(self, message: Message):
        response = await self.conversations.say(message.text)
        resp_msg = Message(
            text=response,
            response_to=message.src_message,
        )
        await self.rcv_queue.put(resp_msg)
