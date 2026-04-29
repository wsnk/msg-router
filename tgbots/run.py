from .messengers.telegram import TelegramBot
from .types import Message, CommunicationPeer, BotConfig
from .storage import Storage
from .log import dbg, inf
from .ai_client.ai_compeer import AiCommunicationPeer
from .ai_client.client import create_client, ClientType
import asyncio


async def _fwd_loop(a: CommunicationPeer, b: CommunicationPeer):
    async def _fwd(src: CommunicationPeer, dst: CommunicationPeer):
        inf("Started forwarding loop: %s -> %s", src, dst)
        async for msg in src.receive():
            await dst.send(msg)

    dbg("Starting forwarding loops between %s and %s...", a, b)
    await asyncio.gather(_fwd(a, b), _fwd(b, a))


async def run(cfgs: list[BotConfig]):
    bots = []
    for cfg in cfgs:
        tg_bot = TelegramBot(token=cfg.bot_token)
        ai_bot = AiCommunicationPeer(ai_client=create_client(type=ClientType.OPENROUTER))
        bots.append(
            (tg_bot, ai_bot)
        )

    try:
        await asyncio.gather(
            *[_fwd_loop(tg_bot, ai_bot) for (tg_bot, ai_bot) in bots]
        )
    except asyncio.CancelledError:
        logging.info("Bots stopped by user.")



if __name__ == "__main__":
    import logging

    logging.basicConfig(level=logging.DEBUG)

    configs = Storage().load_bot_configs()

    asyncio.run(run(configs))