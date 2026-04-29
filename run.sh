#!/bin/bash

REPO_ROOT=$(dirname "$(realpath "$0")")
cd "$REPO_ROOT"

source .env
# export BOT_TOKEN
export OPENAI_API_KEY
export OPENROUTER_API_KEY
export TGBOTS_ENCRYPTION_PASSWORD

# uv run python -m tgbots "$@"
uv run python -m tgbots.run "$@"
