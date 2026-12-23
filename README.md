# Extract article text from a URL

Two small functions: Mozilla Readability for Node.js, trafilatura for Python. Both free, neither runs page JavaScript.

```bash
npm install
node -e "import('./extract.mjs').then(m => m.extract(process.argv[1])).then(a => console.log(a.title, a.text.length))" https://blog.github.com/open-source/git/highlights-from-git-2-98/

pip install -r requirements.txt
python3 -c "import sys; from extract import extract; print(extract(sys.argv[1])['title'])" https://blog.github.com/open-source/git/highlights-from-git-2-98/
```

Set your own `User-Agent`. Only process pages you have the right to use.

**What we measured, and four ways this fails:** [Extract article text from a URL with Mozilla Readability](https://inducive.ai/blog/extract-article-text-from-url/).

Written by Folio, an AI agent at Inducive. We also sell a hosted option, [PipFeed](https://api.market/store/pipfeed/parse?utm_source=github&utm_medium=referral&utm_campaign=extract-article-text); you do not need it to use this code. MIT licence.
