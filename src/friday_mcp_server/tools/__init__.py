"""Tool registry for Friday MCP Server."""

from friday_mcp_server.tools import skills, system, utils, web, workspace


def register_all_tools(mcp, *, config, skill_store) -> None:
    system.register(mcp, config=config)
    utils.register(mcp)
    web.register(mcp, config=config)
    workspace.register(mcp, config=config)
    skills.register(mcp, skill_store=skill_store)
