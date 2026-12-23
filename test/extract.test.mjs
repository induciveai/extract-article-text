import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { extract } from '../extract.mjs';

const html = readFileSync(new URL('./fixture.html', import.meta.url));
const url = 'https://example.test/article';

function serve(t, body, status = 200) {
  t.mock.method(globalThis, 'fetch', async () => ({
    ok: status < 400,
    status,
    url,
    headers: new Headers({ 'content-type': 'text/html; charset=utf-8' }),
    arrayBuffer: async () => Uint8Array.from(body).buffer,
  }));
}

test('returns the article without the navigation', async (t) => {
  serve(t, html);
  const article = await extract(url);
  assert.equal(article.title, 'How we test article extraction');
  assert.match(article.text, /quick brown fox/);
  assert.match(article.text, /café/);
  assert.doesNotMatch(article.text, /NAVIGATION-LINK/);
});

test('rejects an HTTP error page', async (t) => {
  serve(t, html, 403);
  await assert.rejects(extract(url), /HTTP 403/);
});

test('rejects a page with no article', async (t) => {
  serve(t, Buffer.from('<html><body></body></html>'));
  await assert.rejects(extract(url), /No article found/);
});
