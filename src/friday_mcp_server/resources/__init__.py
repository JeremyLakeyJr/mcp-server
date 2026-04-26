"""Resource registry for Friday MCP Server."""

from friday_mcp_server.resources import data


def register_all_resources(mcp, *, config, skill_store) -> None:
    data.register(mcp, config=config, skill_store=skill_store)
