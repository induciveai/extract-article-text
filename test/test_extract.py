import unittest
from pathlib import Path
from unittest.mock import patch

import requests

from extract import extract

HTML = Path(__file__).with_name("fixture.html").read_bytes()
URL = "https://example.test/article"


def response(body, status=200):
    res = requests.Response()
    res._content = body
    res.status_code = status
    res.url = URL
    return res


class ExtractTest(unittest.TestCase):
    def test_returns_the_article_without_the_navigation(self):
        with patch("requests.get", return_value=response(HTML)):
            article = extract(URL)
        self.assertEqual(article["title"], "How we test article extraction")
        self.assertIn("quick brown fox", article["text"])
        self.assertIn("café", article["text"])
        self.assertNotIn("NAVIGATION-LINK", article["text"])

    def test_rejects_an_http_error_page(self):
        with patch("requests.get", return_value=response(HTML, 403)):
            with self.assertRaises(requests.HTTPError):
                extract(URL)

    def test_rejects_a_page_with_no_article(self):
        with patch("requests.get", return_value=response(b"<html><body></body></html>")):
            with self.assertRaisesRegex(ValueError, "No article found"):
                extract(URL)
