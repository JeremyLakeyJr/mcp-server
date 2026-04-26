"""Web research and live-news tools."""

from __future__ import annotations

import asyncio
import re
import xml.etree.ElementTree as ET

import httpx

SEED_FEEDS = [
    "https://feeds.bbci.co.uk/news/world/rss.xml",
    "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
]


async def _fetch_feed(client: httpx.AsyncClient, url: str) -> list[dict[str, str]]:
    response = await client.get(url, headers={"User-Agent": "Friday-MCP-Server/0.1"})
    response.raise_for_status()

    root = ET.fromstring(response.content)
    feed_items: list[dict[str, str]] = []
    for item in root.findall(".//item")[:4]:
        description = item.findtext("description") or ""
        feed_items.append(
            {
                "source": url.split("/")[2],
                "title": item.findtext("title") or "Untitled",
                "summary": re.sub(r"<[^>]+>", "", description).strip(),
                "link": item.findtext("link") or "",
            }
        )
    return feed_items


def register(mcp, *, config) -> None:
    @mcp.tool()
    async def search_web(query: str, max_results: int = 5) -> list[dict[str, str]]:
        """Search the web with DuckDuckGo and return the top results."""

        def _search() -> list[dict[str, str]]:
            from duckduckgo_search import DDGS

            with DDGS() as ddgs:
                return [
                    {
                        "title": result.get("title", ""),
                        "snippet": result.get("body", ""),
                        "url": result.get("href", ""),
                    }
                    for result in ddgs.text(query, max_results=max_results)
                ]

        return await asyncio.to_thread(_search)

    @mcp.tool()
    async def fetch_url(url: str) -> str:
        """Fetch the raw text of a URL, truncated to the configured limit."""
        async with httpx.AsyncClient(follow_redirects=True, timeout=15.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.text[: config.max_fetch_chars]

    @mcp.tool()
    async def get_world_news() -> list[dict[str, str]]:
        """Fetch a multi-source snapshot of world headlines."""
        async with httpx.AsyncClient(follow_redirects=True, timeout=15.0) as client:
            results = await asyncio.gather(*[_fetch_feed(client, url) for url in SEED_FEEDS])
        return [item for group in results for item in group]
