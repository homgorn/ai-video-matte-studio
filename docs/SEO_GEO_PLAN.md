# SEO / GEO plan for AI Video Matte Studio

> Applied the `seo-specialist-webmaster` skill (stages 1–10) to a brand-new site. New site = no history, no positions, no backlink data. We do not fabricate metrics. This file records the process and checkable artifacts only.

## Stage 1 — Base analysis
- Site did not exist before 2026-11-30. Baseline: no indexed pages, no backlinks, no Search Console / Yandex Webmaster data. **Gap: user must provide access if historical data is needed.**
- Live URL after deploy: https://homgorn.github.io/ai-video-matte-studio/ (MEASURED via webfetch 2026-11-30).

## Stage 2 — Competitors
- Competitor set to analyse in the most competitive region (US): RunPod blog/docs, Vast.ai docs, Replicate model pages, Colab docs, fal.ai blog. **Gap: no automated SERP/Keys.so data** — do not invent positions.

## Stage 3 — Audits (local, no external services)
- Local artifact audit: `site/index.html`, `calculator.html`, `workflows.html`, `research.html`, `style.css`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.nojekyll`.
- After deploy: verify with browser/Lighthouse when tools available. **Gap: no browser devtools MCP connected.**

## Stage 4 — Implementation (done)
- Answer-First intro paragraph in first ~300 chars under H1 on every page.
- High fact density: tables (6-stage table, GPU tiers, provider prices), `<dl>` definitions, exact numbers with units (16–24 GB, 48 kHz, −14 LUFS, 30 hr/week).
- Trust citations: official provider pricing URLs in research page and sources section.
- Entity disambiguation: consistent name "AI Video Matte Studio" + alternateName "MatteForge" in JSON-LD, README, site, repo description.
- JSON-LD `SoftwareApplication`, canonical URLs, OG tags, robots, sitemap, llms.txt.

## Stage 5 — Semantics
Target query clusters (grouped, not keyword stuffing):
| Cluster | Example queries | Landing page |
|---------|----------------|--------------|
| Core problem | "remove video background locally", "local AI video matting" | index.html |
| GPU choice | "GPU for video matting 16GB", "RunPod vs Vast.ai for AI video" | research.html, calculator.html |
| Workflows | "MatAnyone2 workflow", "Colab video matting", "RTX 3090 video matting" | workflows.html |
| Tools | "GPU cost calculator", "AI video background remover cost" | calculator.html |
| Errors | "MatAnyone2 OOM", "torchvision read_video removed", "cublas64_12.dll" | index/research (FAQ to add) |

## Stage 6 — Page creation
Pages created: 4 (home, calculator, workflows, research). Metadata unique per page. URLs flat, stable.

## Stage 7 — Relevance
- Each page targets one cluster; internal links between pages; GitHub links to source docs.
- No hidden keyword blocks, no form over substance.

## Stage 8 — Links / boosters
- **Not started.** No paid links, no PBN, no manipulation. Need user decision before any external promotion. Suggested ethical first steps: submit repo to awesome-list PRs, post build log on DEV/Medium/Reddit (informational, not spam).

## Stage 9 — GEO (what we did on-page)
- llms.txt with key facts and source-of-truth links.
- JSON-LD entity with alternateName and codeRepository.
- Answer-First + fact tables (LLM chunk-friendly 200–500 token sections).
- Gaps: no external brand mentions yet; no webmaster-panel registrations. **Need user action**: register site in Google Search Console / Yandex Webmaster / Bing Webmaster Tools, and verify.

## Stage 10 — Growth
- Next check after real benchmark: add MEASURED numbers to `tests/BENCHMARKS.md` and reflect them on the site (fact density grows).
- Quarterly price refresh from official provider pages.
- Do not promise positions or traffic. Only process and artifacts are promised.
