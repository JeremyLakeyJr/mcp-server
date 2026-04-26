"""Prompt registry for Friday MCP Server."""

from friday_mcp_server.prompts import templates


def register_all_prompts(mcp) -> None:
    templates.register(mcp)
