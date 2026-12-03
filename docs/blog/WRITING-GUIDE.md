# Crawl Space Cost Guide blog: writing and publishing guide

The rulebook for every article on /blog/. The scheduled blog task follows it end to end; a human writer should too.

The site is an independent, plain-English cost resource for **homeowners dealing with crawl space, foundation and
basement water problems** (encapsulation, vapor barriers, foundation cracks and settling, sagging floors, waterproofing,
sump pumps, mold). It sells nothing and takes no referral fees. Readers are about to spend thousands of dollars on
work they can't easily inspect, so every article must be accurate, specific, sourced and genuinely more useful than
what ranks on page one today.

---

## 0. Quality first (read this before every run)

The blog posts **twice a week** on purpose. In late November 2026 Google pulled back search visibility on Matt's
newest sites right after a burst of fast publishing. Fewer, clearly better articles is the response.

1. **Information gain or no article.** Before writing, read the top 5 results for the primary keyword
   (get_serp_results, then open them). Write down at least **3 specific things this article will give the reader
   that none of them do**: for example sourced cost tables, official guidance (EPA, DOE, CPSC, state agencies,
   building code summaries), a decision checklist, a worked cost example, the insurance angle. If you can't find 3,
   choose a different topic.
2. **Refresh before you add.** If an existing article or cost guide already covers half or more of the search intent,
   don't write a near-duplicate. Improve that page instead and report the run as a refresh. A refresh counts as this
   run's post.
3. **Can't beat page one? Skip it.** If page one is all official sites or huge publishers answering well, pick another topic.
4. **No padding.** No generic intros, nothing written only to reach a word count.
5. **Every specific claim comes from a source you actually opened** during this run (or one already cited in
   `content/common.py`, re-checked if the figure matters).
6. **One article per run, never more.** Don't change the schedule or publish extra posts.
7. In the final report, list the 3+ information-gain points and whether this was a new article or a refresh.

---

## 1. Choose the topic and keywords (OpenSEO + web search)

OpenSEO project: **Crawl Space & Foundation Cost Guides**, `2a1e3c97-4510-428b-8e94-44ca18070da1` (US / English).
Never use another site's project. Budget about 150-400 credits per article; never start a batch over 2,000.

1. Read `docs/blog/topics.md` and the `keywords` of every article in `data/blog_articles.json`. Never reuse another
   article's primary keyword or search intent, and don't duplicate a cost guide (`content/guides_crawl.py`,
   `guides_foundation.py`, `guides_moisture.py`). Blog posts answer the questions *around* the cost guides:
   symptoms, decisions, how-tos, seasonal problems, insurance, hiring.
2. Check timing. Seasonal topics publish 2-6 weeks before their peak: frozen pipes and winter crawl space care
   (November-January), spring rain and basement leaks (February-April), summer humidity, condensation and mold
   (May-July), hurricane and flood prep (June-August), fall gutter and drainage prep (September-October).
3. Prefer topics close to expensive decisions, where advertisers pay well: whether a repair is needed, choosing a
   method, judging a quote, insurance, hiring and warranties.
4. Confirm the candidate with OpenSEO: `get_keyword_metrics` on the shortlist (or `research_keywords` with 1-3 seeds),
   `get_search_console_performance` if Search Console is connected, and `get_serp_results` for the primary keyword.
5. Pick ONE primary keyword (real demand, KD preferably under 30, a beatable page one) and 4-9 secondary keywords.
6. Evergreen: no years in the slug, title, seo_title, h1, description or keywords.

## 2. Research the facts

- Official sources first: EPA (mold, moisture, radon), U.S. DOE / Building America Solution Center / ENERGY STAR
  (insulation, sealed crawl spaces), CPSC (heater and heat tape safety), FEMA (flood), state agencies, the
  International Residential Code as summarized by official sources.
- Cost figures only from published cost surveys (HomeGuide, HomeAdvisor/Angi, Fixr, This Old House and similar),
  always attributed in the text and listed in `sources`. Reuse sources already in `content/common.py` where they fit.
- **Never invent** statistics, prices, quotes, studies, reviews or personal experiences. If a fact can't be verified,
  leave it out. Arithmetic you do yourself (per-sq-ft x area) must be labeled as such.
- No "best company" rankings or contractor recommendations. We don't sell repairs or take referral fees.

## 3. Write the article

Files:
- Body: `data/blog_content/<slug>.html` - an HTML fragment (no `<html>`, `<head>` or `<h1>`).
- Metadata: append an object to `data/blog_articles.json` (2-space indent):

```json
{
  "slug": "keep-crawl-space-pipes-from-freezing",
  "title": "Display title for cards and breadcrumbs",
  "seo_title": "60 characters or fewer, primary keyword first",
  "h1": "The on-page headline",
  "description": "140-160 characters: primary keyword early, the concrete benefit, a reason to click.",
  "excerpt": "1-2 sentences for article cards.",
  "deck": "1-2 sentences shown under the H1.",
  "date": "YYYY-MM-DD (today, America/Los_Angeles)",
  "category": "Crawl spaces | Foundations | Water and mold | Hiring and quotes",
  "keywords": ["primary keyword", "secondary 1", "..."],
  "image": "<Commons file name, without File:, already in data/commons_images.json>",
  "caption": "What the hero photo shows",
  "faq": [["Question?", "Answer (HTML allowed)."]],
  "sources": [["Source name", "https://..."]],
  "related": ["/crawl-space/.../", "/foundation/.../", "/moisture/.../", "/blog/.../"]
}
```

Structure of the body:
- Lede: answer the search in 2-3 sentences, primary keyword in **bold** within the first 100 words.
- A "Quick answer" callout: `<div class="note"><p><b>Quick answer:</b> ...</p></div>`.
- 6-10 `<h2 id="...">` sections; the primary keyword in at least one H2. (The page builds its own TOC, FAQ, sources
  list and related cards - don't repeat them in the body.)
- At least one cost or comparison `<table>` (wrap in `<div class="tablewrap">`).
- Photos: at least 2 in-article markers `<!--IMG:<Commons file name>|<caption>-->` plus the hero `image`.
- 6+ internal links in the body, including at least one cost guide (`/crawl-space/`, `/foundation/`, `/moisture/`)
  and, where it fits, a calculator (`/calculators/...`). 3+ external sources, 2+ of them official, linked inline.
- 1,800-3,000 words, plain friendly US English, short paragraphs, no hype.
- Safety first: structural, electrical, gas and mold work carry real risk; say when to call a licensed professional
  or structural engineer. Mention insurance where it genuinely matters.
- Model article: `data/blog_content/keep-crawl-space-pipes-from-freezing.html`.

## 4. Photos

Wikimedia Commons only, freely licensed (public domain, CC0, CC BY, CC BY-SA). Never guess a license.

```
python3 tools/commons_images.py search "sump pump"
python3 tools/commons_images.py add "File:Exact file name.jpg" ...
```
Commons rate-limits cloud IPs heavily; the script waits and retries, so run it in the background. Captions must
describe what the photo actually shows. Reusing photos already in `data/commons_images.json` is fine.

## 5. Check (all must pass before publishing)

```
python3 build.py
python3 tools/blog_check.py <slug>      # must end "Problems: 0"; fix warnings you reasonably can
python3 tools/blog_check.py --all       # Problems: 0
python3 tools/check.py                  # Problems: 0
```
Then serve `public/` (`python3 -m http.server 8765 -d public`) and load `/blog/<slug>/` with Playwright at 390px and
1440px: no sideways scroll, photos load, TOC links jump, FAQ opens. Re-read the article as an editor, checking every
fact against its source.

## 6. Publish

- Move the topic from Backlog to Published in `docs/blog/topics.md`; add good new keyword ideas to the backlog.
- Commit only the article, its metadata, topics.md, new photos, `data/lastmod.json` and the rebuilt `public/`.
  Message: `Blog: <title>`.
- `git pull --rebase origin main`, rebuild and re-check if anything changed, then `git push origin main`.
  Pushing to main deploys through Cloudflare Workers Builds once the repo is connected.
- Save the article's keywords to the OpenSEO project (save_keywords, free) and append a research-log entry.
