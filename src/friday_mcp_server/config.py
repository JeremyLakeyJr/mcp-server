"""Environment-backed configuration for the Friday MCP server."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Config:
    server_name: str
    transport: str
    workspace_root: Path
    skills_root: Path
    allow_external_paths: bool
    default_command_timeout: int
    max_fetch_chars: int


def load_config() -> Config:
    transport = os.getenv("FRIDAY_MCP_TRANSPORT", "stdio").strip().lower()
    if transport not in {"stdio", "sse"}:
        raise ValueError("FRIDAY_MCP_TRANSPORT must be either 'stdio' or 'sse'.")

    workspace_root = Path(
        os.getenv("FRIDAY_MCP_WORKSPACE_ROOT", str(PROJECT_ROOT))
    ).expanduser()
    skills_root = Path(
        os.getenv("FRIDAY_MCP_SKILLS_ROOT", str(PROJECT_ROOT / "skills"))
    ).expanduser()

    return Config(
        server_name=os.getenv("FRIDAY_MCP_SERVER_NAME", "Friday MCP Server"),
        transport=transport,
        workspace_root=workspace_root.resolve(),
        skills_root=skills_root.resolve(),
        allow_external_paths=_as_bool(
            os.getenv("FRIDAY_MCP_ALLOW_EXTERNAL_PATHS"), default=False
        ),
        default_command_timeout=int(
            os.getenv("FRIDAY_MCP_DEFAULT_COMMAND_TIMEOUT", "30")
        ),
        max_fetch_chars=int(os.getenv("FRIDAY_MCP_MAX_FETCH_CHARS", "8000")),
    )


config = load_config()
