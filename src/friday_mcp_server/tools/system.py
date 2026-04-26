"""System tools such as time and host details."""

from __future__ import annotations

import datetime
import platform


def register(mcp, *, config) -> None:
    @mcp.tool()
    def get_current_time() -> str:
        """Return the current date and time in ISO 8601 format."""
        return datetime.datetime.now(datetime.UTC).isoformat()

    @mcp.tool()
    def get_system_info() -> dict:
        """Return basic information about the server host."""
        return {
            "server_name": config.server_name,
            "transport": config.transport,
            "workspace_root": str(config.workspace_root),
            "skills_root": str(config.skills_root),
            "os": platform.system(),
            "os_version": platform.version(),
            "machine": platform.machine(),
            "python_version": platform.python_version(),
        }
