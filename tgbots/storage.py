from .types import BotConfig
from .utils import Encrypyption
from .log import dbg
from pathlib import Path
import json
import os


PACKAGE_DIR = Path(__file__).parent.resolve()
CONFIG_PATH = PACKAGE_DIR/"../data/config.json"


class Storage:
    def load_bot_configs(self) -> list[BotConfig]:
        enc = Encrypyption(os.getenv("TGBOTS_ENCRYPTION_PASSWORD"))

        configs = []

        with open(CONFIG_PATH, "r") as f:
            data = json.load(f)

        for it in data:
            bot_token_enc = it.pop("bot_token")
            if not bot_token_enc:
                raise ValueError("bot_token is required in config")

            bot_token = enc.decrypt(bytes.fromhex(bot_token_enc))
            configs.append(BotConfig(bot_token=bot_token, **it))

        return configs
