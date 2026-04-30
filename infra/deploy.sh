#!/usr/bin/env bash

THIS_DIR="$(readlink -f $(dirname $0))"
HOST="${DEPLOY_HOST:-"@local"}"

cd $THIS_DIR && uv run pyinfra $HOST ./deploy.py "$@"