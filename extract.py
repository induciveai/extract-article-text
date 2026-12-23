import requests
import trafilatura


def extract(url):
    res = requests.get(
        url,
        headers={
            "User-Agent": "YourBot/1.0 (+https://example.com/bot)",
            "Accept-Language": "en",
        },
        timeout=20,
    )
    res.raise_for_status()  # a bot check or error page is not an article

    doc = trafilatura.bare_extraction(res.content, url=res.url, with_metadata=True)
    if doc is None:
        raise ValueError(f"No article found at {url}")
    return {"title": doc.title, "author": doc.author, "date": doc.date, "text": doc.text}
