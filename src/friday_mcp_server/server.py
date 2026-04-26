"""FastMCP server bootstrap for Friday MCP Server."""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from friday_mcp_server.config import config
from friday_mcp_server.prompts import register_all_prompts
from friday_mcp_server.resources import register_all_resources
from friday_mcp_server.skill_store import SkillStore
from friday_mcp_server.tools import register_all_tools

skill_store = SkillStore(config.skills_root)


def build_server() -> FastMCP:
    mcp = FastMCP(
        name=config.server_name,
        instructions=(
            "You are the Friday MCP Server. Expose research, workspace, and "
            "skill-management capabilities to AI clients. Skills are installable "
            "markdown assets that may be researched, authored, downloaded, "
            "activated, and rolled back automatically when needed."
        ),
    )

    register_all_tools(mcp, config=config, skill_store=skill_store)
    register_all_prompts(mcp)
    register_all_resources(mcp, config=config, skill_store=skill_store)
    return mcp


mcp = build_server()


def main() -> None:
    mcp.run(transport=config.transport)
