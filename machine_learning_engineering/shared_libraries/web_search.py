from __future__ import annotations

from typing import List, Dict
import requests
from machine_learning_engineering.shared_libraries.logger import get_logger

log = get_logger("web_search")

SEARXNG_BASE_URL = "http://localhost:8888"


def web_search(query: str, max_results: int = 5) -> List[Dict[str, str]]:
    """Search the web via SearXNG and return a list of results.

    Each result contains: title, href, and body snippet.
    """
    log.info(f"Searching web: query='{query}', max_results={max_results}")
    results: List[Dict[str, str]] = []

    try:
        response = requests.get(
            f"{SEARXNG_BASE_URL}/search",
            params={
                "q": query,
                "format": "json",
            },
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()

        for r in data.get("results", [])[:max_results]:
            results.append({
                "title": r.get("title", ""),
                "href": r.get("url", ""),
                "body": r.get("content", ""),
            })
        log.info(f"Search returned {len(results)} results")
    except requests.RequestException as e:
        log.error(f"SearXNG search error: {e}")

    return results
