"""Utility tools for text and JSON handling."""

from __future__ import annotations

import json


def register(mcp) -> None:
    @mcp.tool()
    def format_json(data: str) -> str:
        """Pretty-print a JSON string."""
        parsed = json.loads(data)
        return json.dumps(parsed, indent=2, sort_keys=True)

    @mcp.tool()
    def word_count(text: str) -> dict:
        """Count characters, words, and lines in a block of text."""
        return {
            "characters": len(text),
            "words": len(text.split()),
            "lines": len(text.splitlines()),
        }
