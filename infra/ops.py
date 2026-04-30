from pyinfra.api import operation, StringCommand
from pyinfra.operations import files
import shlex
from io import StringIO


UV_ENSURE_BASH = """
if ! command -v uv &>/dev/null ; then
    echo "Installing uv..." >&2
    curl -LsSf https://astral.sh/uv/install.sh | { UV_NO_MODIFY_PATH=1 sh ; }
fi
"""

UV_SYNC = """
PATH="$HOME/.local/bin:$PATH"
uv sync 
"""


@operation(is_idempotent=True)
def uv_ensure():
    """
    Ensures `uv` is isntalled
    """
    yield StringCommand(f"bash -c {shlex.quote(UV_ENSURE_BASH)}")


@operation(is_idempotent=True)
def uv_sync():
    yield StringCommand(f"bash -c {shlex.quote(UV_SYNC)}")


@operation(is_idempotent=True)
def file_write(content, dest, mode, user=None, group=None):
    """
    Create text file with the given content
    """

    content = StringIO(content)

    yield from files.put._inner(
        src=content,
        dest=str(dest),
        mode=mode,
        user=user,
        group=group
    )


@operation(is_idempotent=True)
def systemd_service(name, description, user, working_directory, exec_start):
    """
    Make simple systemd service
    """

    yield from file_write._inner(
        content=f"""
[Unit]
Description={description}
After=network.target

[Service]
Type=simple
User={user}
WorkingDirectory={working_directory}
ExecStart={exec_start}
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
""",
        dest=f"/etc/systemd/system/{name}.service",
        mode="644"
    )
