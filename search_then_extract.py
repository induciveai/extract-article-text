"""Search with one API, then read each result with PipFeed."""
import os

import requests

query = "Google Custom Search JSON API shutting down, what to use instead"

# 1. Search. Exa here; any search API that returns URLs works the same way.
search = requests.post(
    "https://api.exa.ai/search",
    headers={"x-api-key": os.environ["EXA_API_KEY"]},
    json={"query": query, "numResults": 3, "type": "auto"},
    timeout=30,
)
search.raise_for_status()
links = [result["url"] for result in search.json()["results"]]

# 2. Extract. One PipFeed call per link.
for url in links:
    reply = requests.post(
        "https://prod.api.market/api/v1/pipfeed/parse/extract",
        headers={"x-api-market-key": os.environ["API_MARKET_KEY"]},
        json={"url": url},
        timeout=40,
    )
    print(url)
    if reply.status_code != 200:
        print(f"  failed: HTTP {reply.status_code}")
        continue
    article = reply.json()
    # A 200 can still carry almost nothing. Check before you use it.
    if (article.get("length") or 0) < 500:
        print(f"  too short: {article.get('length')} characters, skip it")
        continue
    print(f"  title:  {article.get('title')}")
    print(f"  date:   {article.get('date') or '(none)'}")
    print(f"  length: {article.get('length')} characters")
    print(f"  starts: {(article.get('text') or '').strip()[:90]!r}")
