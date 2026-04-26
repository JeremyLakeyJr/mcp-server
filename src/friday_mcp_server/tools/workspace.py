"""Workspace file and shell tools."""

from __future__ import annotations

import asyncio
from pathlib import Path


def register(mcp, *, config) -> None:
    def _resolve_path(path: str) -> Path:
        raw_path = Path(path).expanduser()
        resolved = (
            raw_path.resolve()
            if raw_path.is_absolute()
            else (config.workspace_root / raw_path).resolve()
        )
        if config.allow_external_paths:
            return resolved
        if resolved != config.workspace_root and config.workspace_root not in resolved.parents:
            raise ValueError(
                f"Path '{path}' is outside the workspace root {config.workspace_root}."
            )
        return resolved

    @mcp.tool()
    def list_workspace(path: str = ".", max_depth: int = 2) -> list[str]:
        """List files and directories under the configured workspace root."""
        root = _resolve_path(path)
        entries: list[str] = []
        max_depth = max(0, max_depth)
        base_depth = len(root.parts)

        for item in sorted(root.rglob("*")):
            depth = len(item.parts) - base_depth
            if depth > max_depth:
                continue
            entries.append(str(item.relative_to(config.workspace_root)))

        if root.is_dir():
            entries.insert(0, str(root.relative_to(config.workspace_root)))
        return entries

    @mcp.tool()
    def read_file(path: str, start_line: int = 1, end_line: int = 200) -> str:
        """Read a file from the workspace with optional line slicing."""
        target = _resolve_path(path)
        if not target.is_file():
            raise ValueError(f"'{path}' is not a file.")
        if start_line < 1 or end_line < start_line:
            raise ValueError("Line range is invalid.")

        lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
        selected = lines[start_line - 1 : end_line]
        numbered = [
            f"{line_number}. {line}"
            for line_number, line in enumerate(selected, start=start_line)
        ]
        return "\n".join(numbered)

    @mcp.tool()
    def write_file(path: str, content: str, overwrite: bool = True) -> dict:
        """Write a file within the workspace."""
        target = _resolve_path(path)
        if target.exists() and not overwrite:
            raise ValueError(f"'{path}' already exists and overwrite is disabled.")

        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return {
            "path": str(target),
            "bytes_written": len(content.encode("utf-8")),
        }

    @mcp.tool()
    async def run_bash(
        command: str,
        timeout: int | None = None,
        working_dir: str = ".",
    ) -> dict:
        """Run a bash command within the workspace root."""
        cwd = _resolve_path(working_dir)
        if not cwd.is_dir():
            raise ValueError(f"'{working_dir}' is not a directory.")

        proc = await asyncio.create_subprocess_shell(
            command,
            cwd=str(cwd),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            executable="/bin/bash",
        )
        timeout = timeout or config.default_command_timeout
        try:
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=timeout)
            timed_out = False
        except asyncio.TimeoutError:
            proc.kill()
            stdout, stderr = await proc.communicate()
            timed_out = True

        return {
            "command": command,
            "cwd": str(cwd),
            "exit_code": proc.returncode if not timed_out else -1,
            "timed_out": timed_out,
            "stdout": stdout.decode(errors="replace"),
            "stderr": stderr.decode(errors="replace"),
        }
