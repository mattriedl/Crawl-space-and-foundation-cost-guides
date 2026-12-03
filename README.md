# Crawl Space Cost Guide

Static site for **crawlspacecostguide.com** (planned domain): independent, sourced cost guides for crawl space,
foundation and basement water work, plus two calculators and a twice-weekly blog. See `SITE_PLAN.md` for the
keyword plan.

```
python3 build.py                 # writes public/ (pages, sitemap.xml, robots.txt, 404, IndexNow key)
python3 tools/check.py           # links, titles <70, descriptions 150-160, one H1, no years, TOC + FAQ
python3 tools/blog_check.py --all
```

- Content: `content/guides_crawl.py`, `guides_foundation.py`, `guides_moisture.py`, calculators in `content/guides.py`,
  home/section/trust pages in `content/pages.py`. Every cost figure cites a source defined in `content/common.py`.
- Photos: `tools/commons_images.py` (Wikimedia Commons, self-hosted WebP, credits in `data/commons_images.json`).
  Photo slots are set in `IMG` in `content/common.py`.
- Blog: `docs/blog/WRITING-GUIDE.md` and `docs/blog/topics.md`.
- Deploy: Cloudflare Workers static assets (`wrangler.jsonc`, worker `crawl-space-cost-guide`). Connect the repo to
  Workers Builds; every push to main deploys `public/`.
- Before launch: set `GTM_ID`/`ANALYTICS_ID` in `build.py`; set `ADSENSE_CLIENT` once AdSense approves the site.
