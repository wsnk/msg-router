from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import Message as TgMessage, Update
from ..types import CommunicationPeer, Message
from ..log import dbg, inf


class TelegramBot(CommunicationPeer):
    def __init__(self, *, token):
        super().__init__()
        self.bot = Bot(
            token=token,
            default=DefaultBotProperties(parse_mode=ParseMode.HTML)
        )
        inf("Initialized Telegram bot with token: %s", token[:3] + "..." + token[-3:])

    async def receive(self):
        offset = None

        async with self.bot:
            while True:
                updates: list[Update] = await self.bot.get_updates(
                    timeout=30,
                    offset=offset
                )
                if not updates:
                    continue

                for it in updates:
                    if it.update_id:
                        offset = it.update_id + 1
                    if not it.message:
                        continue

                    msg: TgMessage = it.message
                    dbg(f"Received message: {msg.text} from chat_id: {msg.chat.id}")
                    yield Message(
                        text=it.message.text,
                        src_message=msg,
                    )

    async def send(self, message: Message):
        reponse_to: TgMessage = message.response_to
        if not reponse_to:
            raise ValueError("response_to is required in message for sending")
        await reponse_to.answer(message.text)
