"""Static and dynamic MCP resources."""


def register(mcp, *, config, skill_store) -> None:
    @mcp.resource("friday-mcp://info")
    def server_info() -> str:
        """Return basic information about this MCP server."""
        return (
            f"{config.server_name}\n"
            "Successor MCP server for Friday.\n"
            f"Transport: {config.transport}\n"
            f"Workspace root: {config.workspace_root}\n"
            f"Skills root: {config.skills_root}"
        )

    @mcp.resource("skills://catalog")
    def skills_catalog() -> str:
        """Return the installed skill catalog."""
        return skill_store.render_skill_catalog()

    @mcp.resource("skills://active")
    def active_skills() -> str:
        """Return the instructions for all active skills."""
        return skill_store.render_active_skill_instructions()
