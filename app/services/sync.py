import asyncio
from typing import List


async def push_translation_to_site(site_url: str, payload: dict) -> dict:
    # Simulate network push and retry behavior
    await asyncio.sleep(0.05)
    return {"site": site_url, "status": "ok"}


async def push_to_sites(sites: List[str], translation: dict) -> List[dict]:
    results = []
    for s in sites:
        res = await push_translation_to_site(s, translation)
        results.append(res)
    return results
