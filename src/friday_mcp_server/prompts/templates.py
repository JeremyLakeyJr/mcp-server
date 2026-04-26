"""Reusable prompt templates exposed by the MCP server."""


def register(mcp) -> None:
    @mcp.prompt()
    def research_missing_capability(task: str, constraints: str = "") -> str:
        """Prompt to investigate a missing capability before authoring a skill."""
        return (
            "Research the capability gap before writing a new skill.\n\n"
            f"Task: {task}\n"
            f"Constraints: {constraints or 'None provided'}\n\n"
            "1. Search for current approaches and official documentation.\n"
            "2. Identify the minimum viable workflow.\n"
            "3. Note safety constraints, required tools, and likely failure modes.\n"
            "4. Produce concrete skill instructions that can be installed as markdown."
        )

    @mcp.prompt()
    def author_skill(
        skill_name: str,
        capability_gap: str,
        available_tools: str = "",
    ) -> str:
        """Prompt to author a skill document with YAML front matter."""
        return (
            "Write a markdown skill document with YAML front matter.\n\n"
            f"Skill name: {skill_name}\n"
            f"Capability gap: {capability_gap}\n"
            f"Available tools: {available_tools or 'Unknown'}\n\n"
            "Requirements:\n"
            "- Use an id made of lowercase letters, numbers, and hyphens.\n"
            "- Include name, version, description, capabilities, and min_server_version.\n"
            "- Write concise, operational instructions for the AI client.\n"
            "- Do not include executable Python code."
        )

    @mcp.prompt()
    def review_skill_candidate(markdown: str) -> str:
        """Prompt to review a candidate skill before installation."""
        return (
            "Review this candidate skill for correctness, safety, and completeness.\n\n"
            f"{markdown}\n\n"
            "Check that the metadata is valid, the instructions are actionable, "
            "and the skill does not assume tools the server does not expose."
        )
