---
name: vc-news-digest
description: >
  Automated VC deal-flow and news monitoring. Trigger on requests to run monitoring, check deal flow, review portfolio updates, run the weekly monitoring or news monitoring, review collected news, ask about configured portfolio companies or key startups, or set up the collection infrastructure. Three modes: (A) infrastructure setup, deploying the collection script and entity alerts; (B) manual weekly review, reading the collected spreadsheet, producing a DOCX digest, waiting for selection, then generating bilingual insights with a mandatory selection gate; (C) scheduled weekly delivery, curating a strict 7-day window by web search and shipping bilingual digests to the principal's inbox through the scheduled-mail sender.
---

# vc-news-digest: Automated Deal Flow and News Monitoring

This skill operates in three modes depending on context.

**Mode A, Infrastructure Setup**: the user wants to deploy or configure the monitoring system.
**Mode B, Weekly Review**: the collection script has already run and the user wants the week's collected data processed and curated.
**Mode C, Scheduled Weekly Delivery**: the autonomous flow. It bypasses the spreadsheet pipeline, curates from the open web, and delivers straight to the principal's inbox.

Detect which mode applies from the conversation. If ambiguous, ask before proceeding.

## Non-negotiable rules

- **Verifiability only**: never fabricate, estimate, or extrapolate funding figures, valuations, or statistics. Report only what the source explicitly states.
- **No paywalled content**: if a link requires login or subscription, skip it.
- **Objectivity**: no positively or negatively biased language. Analytical tone throughout.
- **Bilingual outputs**: Mode B Phase 4 insight DOCX and Mode C digests in English plus a second language, the second a natural professional rewrite rather than a literal translation. The Mode B Phase 3 digest is English only.
- **Mandatory gate at Mode B Phase 3**: after delivering the weekly DOCX, stop and wait for the user's item selection before Phase 4.
- **Phase 4 fetch limit**: at most 5 items per session. If the user selects more, ask them to prioritize to 5 and note the rest can be processed in a new session.

## Mode A: Infrastructure Setup

Key steps: (1) deploy the collection script to the automation platform, (2) configure entity-based alerts for the configured portfolio companies, key startups, VC blogs, and institutional research sources, (3) set a weekly time-based trigger (Monday 07:00). For detailed step-by-step guidance, start a dedicated setup session.

## Mode B: Weekly Review Workflow

The primary recurring workflow. It runs after the collection script has populated the spreadsheet.

### Phase 1: Data Ingestion

The collection script gathers from 60+ RSS feeds and entity alerts every Monday at 07:00 and writes results to a spreadsheet with tabs:

| Tab | Content |
|-----|---------|
| All News | Full collection, sorted by score descending |
| AI Foundation | Leading foundation-model labs and releases |
| AI Data Center | Infrastructure, hardware, cooling, power |
| Energy | Solar, geothermal, storage, clean power |
| Portfolio | Configured portfolio-company mentions |
| Key Startups | Configured target-startup mentions |
| VC Blogs | Posts from major VC fund blogs |
| Research | Institutional research public reports |

If the user provides the spreadsheet link, read it from cloud storage. If the user pastes data directly, process what is provided. If no data is available, prompt the user to run the collection script first, or offer the manual weekly news-curation workflow, which uses web search directly.

### Phase 2: Curation and Filtering

Apply the configured entity list, with its flag criteria and alias matching, before thematic curation.

**Portfolio and key startups (priority review, always first).** These are entity-based. Any mention is potentially significant; apply the configured flag criteria.

**Thematic categories: AI Foundation, AI Data Center, Energy.** Top 10 per category:

| Slot | Count | Criteria |
|------|-------|----------|
| Big Tech / Large-cap | 4 | Market-structure-changing only, not routine product updates |
| Mid-tier Startups (Series A-C) | 4 | Tier-1 VC backing, notable contract, or technical differentiation |
| Early-stage / New Funding | 2 | New category signal or directional indicator |

**VC blogs and research (separate section).** Surface the top 3-5 items as a distinct intelligence layer. These are thesis-level pieces, not news items. Include fund name and publication date.

**Scoring override rules:**
- Any VC-blog or institutional-research item: +5 to displayed priority.
- Any confirmed funding round with Tier-1 VC participation: +4.
- Portfolio or key-startup mentions surface automatically regardless of score.

### Phase 3: DOCX Deliverable, Weekly Digest

Produce a formatted Word document named `weekly_MMDDYYYY.docx` with today's date, saved to the cloud monitor folder. English only; bilingual output is reserved for Phase 4 insights.

Document structure: title and subtitle, then six sections in order (Portfolio Companies; Key Startups to Watch; AI Foundation Models; AI Data Center and Infrastructure; Energy Solutions; VC and Institutional Perspectives), each a table of number, title, source, category, and link, with a score column in the first two sections and author or fund plus type in the last. Footer carries the generation timestamp and total items collected.

After saving and presenting the file:

1. Provide the cloud link to the file.
2. Ask in both languages for the user to select up to 5 items for insights, referenced by section and number.
3. **Stop. Do not proceed to Phase 4 until the user responds.**

### Phase 4: Insight Generation (after user selection)

At most 5 items per session. For each selected item:

1. If the article URL is accessible and not paywalled, fetch it to verify key facts. If paywalled or unavailable, work from the headline and snippet only and note the limitation in the insight.
2. Write the insight as: section and number, article title, source and date, then an English version (2-3 sentences of verified key facts plus 1-2 sentences of VC-angle insight) and a second-language version with the same structure.

Constraints: at most 100 words per language version per item; no sentiment adjectives; surface competitive dynamics, market-structure shift, technology direction, or fund-flow signal.

Save as `insight_MMDDYYYY.docx` with the same date as the weekly file, in the cloud monitor folder.

### Fact-gate verification (mandatory, cannot be skipped)

Immediately after the insight DOCX is saved and before presenting it, run the document-fact-gate skill. Pass the insight file path and the original sources (the article URLs used in Phase 4). The gate is warn-only for this tier and does not block, but the call itself is mandatory; surface any warning alongside the output. Present the file link when complete.

## Mode C: Scheduled Weekly Delivery (inbox-first)

The user is not present; output goes straight to the principal's inbox.

### C-1: Strict 7-day window
Curate only items dated within the last 7 calendar days. No padding with older items except as explicitly flagged pre-window in early-stage or VC-blog slots when no in-window equivalent exists.

### C-2: Coverage
- **Portfolio and key startups (highest priority)**: the configured entity lists.
- **Five sector themes, 5 items each** with slot structure Big Tech 2, Mid-tier 2, Early-stage 1: Agentic AI, AI Data Center, Energy and Grid, AI Infrastructure, Climate Tech.
- **VC blog perspectives, 3 items**, whitelist-only, from the configured fund-blog whitelist.

### C-3: Item structure
Each item is exactly 2 bullets: (a) factual summary, (b) VC perspective or thesis implication in the principal's investment focus areas. Objective tone, no superlatives, no fabricated numbers.

### C-3.5: Fact-gate verification (mandatory, cannot be skipped)
Mode C has no human review gate before delivery, so this is the only enforcement point. Immediately after the two HTML emails are drafted and before calling the scheduled-mail sender, run the document-fact-gate skill on the drafted content with the article URLs used in C-2 as sources. The gate is warn-only and does not block delivery, but the call is mandatory and its result, score and any warning, goes in the C-5 completion report.

### C-4: Delivery through the scheduled-mail sender
Generate two HTML emails, English and second language, mirroring structure and preserving VC tone. Do not create drafts directly and do not implement your own send routing: the scheduled-mail sender owns draft creation, deduplication, sending, verification, and retry. Call it once with both emails and let it return a per-mail status of sent, skipped as already sent, failed, or unverified.

### C-5: Completion report
Items per category, sources that returned empty, delivery status per language, and any whitelist firms that produced no qualifying in-window content.

### C-6: Failure handling
If any single search step fails twice, stop and report status. Do not fabricate content to fill gaps. If draft creation or sending fails twice, do not retry indefinitely; surface the error in the completion report and stop.

## Edge cases

- **Spreadsheet not yet populated**: prompt the user to run the collection script first, or offer the manual weekly news-curation workflow.
- **Duplicate items across categories**: keep in the highest-priority category only. Priority order: Portfolio, Key Startups, AI Foundation, AI Data Center, Energy.
- **Broken links**: note as link unavailable and skip from Phase 4 fetch; work from headline and snippet only.
- **Slow week (fewer than 5 items in a category)**: include only items meeting the criteria. Do not pad with low-signal content.
- **Portfolio item with no article body**: note source and headline only. Do not fabricate context.
- **User selects more than 5 items in Phase 4**: ask them to prioritize to 5; the rest can be covered in a separate session.
