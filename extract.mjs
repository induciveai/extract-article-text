import { Readability } from '@mozilla/readability';
import { JSDOM, VirtualConsole } from 'jsdom';

export async function extract(url) {
  const res = await fetch(url, {
    headers: {
      'User-Agent': 'YourBot/1.0 (+https://example.com/bot)', // say who you are
      'Accept-Language': 'en',
    },
    signal: AbortSignal.timeout(20_000),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status} for ${url}`);

  // Pass bytes, not res.text(), so jsdom can detect non-UTF-8 pages.
  const dom = new JSDOM(Buffer.from(await res.arrayBuffer()), {
    url: res.url,
    contentType: res.headers.get('content-type') ?? 'text/html',
    virtualConsole: new VirtualConsole(), // silences CSS parse noise
  });
  const article = new Readability(dom.window.document).parse();
  if (!article) throw new Error(`No article found at ${url}`);

  return {
    title: article.title,
    author: article.byline,
    date: article.publishedTime, // often null
    text: article.textContent.trim(),
    html: article.content, // sanitise before you render it
  };
}
