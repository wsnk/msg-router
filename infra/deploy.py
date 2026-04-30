from pathlib import Path
from pyinfra.operations import server
from pyinfra.operations import files
from pyinfra.operations import systemd
from ops import uv_ensure, uv_sync, systemd_service, file_write


SERVICE = "msg-router"
SERVICE_USER = "msg-router"
SERVICE_HOME = Path(f"/opt/{SERVICE_USER}")
SERVICE_RUN = SERVICE_HOME/"service-run.sh"

PROJECT_DIR = Path("/home/wsnk/Development/tgbots-poc")
TESTING = True


server.user(
    _sudo=True,

    user=SERVICE_USER,
    home=SERVICE_HOME,
    ensure_home=True,

    # no-human user
    system=True,
    password="!",
    delete_keys=True,
    shell="/usr/sbin/nologin",
)


files.sync(
    _sudo=True,

    src=str(PROJECT_DIR/"tgbots"),
    dest=str(SERVICE_HOME/"tgbots"),
    exclude_dir=["__pycache__"],
    user=SERVICE_USER,
    group=SERVICE_USER
)

for f in ("pyproject.toml", "uv.lock", "run.sh"):
    files.put(
        _sudo=True,
        src=str(PROJECT_DIR/f),
        dest=str(SERVICE_HOME),
        mode=True,
        user=SERVICE_USER,
        group=SERVICE_USER
    )


uv_ensure(_sudo=True, _sudo_user=SERVICE_USER)
uv_sync(_sudo=True, _sudo_user=SERVICE_USER, _chdir=str(SERVICE_HOME))

file_write(
    _sudo=True,
    content=f"""#!/usr/bin/sh
PATH=$HOME/.local/bin:$PATH
{SERVICE_HOME}/run.sh
""",
    dest=SERVICE_RUN,
    mode="544",
    user=SERVICE_USER,
    group=SERVICE_USER
)


if TESTING:
    for f in (".env",):
        files.put(
            _sudo=True,
            src=str(PROJECT_DIR/f),
            dest=str(SERVICE_HOME),
            mode="400",
            user=SERVICE_USER,
            group=SERVICE_USER
        )

    files.sync(
        _sudo=True,
        src=str(PROJECT_DIR/"data"),
        dest=str(SERVICE_HOME/"data"),
        user=SERVICE_USER,
        group=SERVICE_USER,
        mode="550"
    )


systemd_service(
    SERVICE_USER,
    description="Message Router Service",
    user=SERVICE_USER,
    working_directory=SERVICE_HOME,
    exec_start=SERVICE_RUN,
    _sudo=True
)

systemd.daemon_reload(_sudo=True)
systemd.service(
    _sudo=True,
    service=SERVICE,
    # enabled=True,
    running=True,
    restarted=True
)