---
name: weak-signal-scanner
description: >
  Weak Signal Scanner. Scans non-mainstream sources (preprints, open-source trending lists, technical forums, niche newsletters, new-fund first bets, accelerator batches, technical conference papers) for early signals that mainstream channels do not cover, and delivers a scored digest by email.

  Trigger when the user asks to run the signal scanner, scan non-mainstream sources, or pull today's weak signals, or makes any request to scan non-mainstream sources for emerging tech or VC signals.

  Do not trigger for mainstream news curation, portfolio tracking, deep theme analysis, or single-company research.
---

# Weak Signal Scanner

## Purpose

**Primary goal**: find out what you do not know.
**KPI**: coverage breadth plus the share of non-mainstream sources. Signals that overlap with mainstream skills are treated as noise.
**Output**: email body to the principal's inbox, sent through the scheduled-mail sender (direct mail API, no browser).
**Cadence**: every other day.

## Source list

Use only the sources below. Exclude the mainstream sources the news-curation skill covers, such as general business press and large VC blogs.

| Source | Type | Access method | Minimum searches |
|--------|------|---------------|------------------|
| arXiv (cs.AI, cs.DC, cs.AR, eess.SY) | Papers | Web search for papers with surging citations or bookmarks in the last 7 days | 2 |
| GitHub Trending | Open source | Weekly trending repos, filtered to infra, ML, and energy | 2 |
| Hacker News | Community | Posts with 500+ upvotes where founders or researchers appear in comments | 2 |
| New-fund first bets | Investment pattern | New portfolio companies of funds launched in the last 1-2 years | 2 |
| Niche newsletters | Sector-specific | Sector newsletters covering AI systems, energy, and semiconductors | 2 |
| Accelerator batches | Startups | Latest cohort announcements and patterns | 1 |
| Technical conference papers | Academic | Recent accepted or spotlight papers at major systems, ML, and hardware venues | 1 |

**Run at least 12 web searches in total.** Per-source counts above are minimums; adjust upward freely.

## Execution workflow

### Phase 1: Fetch prior digests (baseline for repeat-signal tagging)

Fetch the previous two signal-scanner emails from the principal's mailbox.

```
query: "subject:[Signal Scanner]"
maxResults: 2
```

Extract the keywords, company names, and technology names from each email. This list is the Phase 4 repeat baseline. If the mailbox lookup fails, skip repeat tagging and continue with the rest.

### Phase 2: Source scan (web search)

Search each source. Example queries:

- `arXiv cs.AI cs.DC trending papers this week citations`
- `arXiv cs.AR eess.SY new papers power inference hardware`
- `GitHub trending repositories machine learning infrastructure this week`
- `GitHub trending energy AI hardware repositories week`
- `Hacker News top posts AI energy data center 500 points`
- `Hacker News Show HN AI infrastructure agentic`
- `new venture fund first investment AI infrastructure`
- `sector newsletter highlights this week AI systems energy`
- `accelerator batch AI infrastructure energy startups`
- `systems ML hardware conference accepted papers spotlight`

Select only signals meeting these criteria:
- Not already covered by mainstream sources; if general business press or large VC blogs covered it, exclude it
- An unknown company, paper, or repo appears
- A top-tier VC is betting on the company for the first time
- A topic suddenly rising in technical-community attention

### Phase 3: Curation and scoring

Group by category, targeting 5-10 signals in total:

- **AI Infra / Agentic AI**
- **Data Center / Power**
- **Energy / Climate**
- **Semiconductors / Hardware**
- **VC Signal** (new-fund bets, partner reactions)
- **Research Front** (papers, open source)

Mark each signal's intensity:

| Intensity | Criterion |
|-----------|-----------|
| HIGH | Appears in multiple non-mainstream sources at once, or a top-tier VC bet is first disclosed |
| MED | Single source, but clear technical impact |
| LOW | Reference only, still early |

### Phase 4: Repeat-signal tagging

Compare against the keyword list from Phase 1. Tag any keyword or topic appearing again in this digest as a repeat. Tagged items become theme memo topic candidates.

### Phase 5: Email draft and send

#### Step 5a: Compose the email

```
Subject: [Signal Scanner] YYYY.MM.DD, today's weak signals

WEAK SIGNAL SCANNER | {date}

[AI Infra / Agentic AI]
- HIGH {one-line signal} [#AIInfra], {source/link}
- MED {one-line signal} [#AgenticAI], {source/link}

[Data Center / Power]
- MED {one-line signal} [#DCPower], {source/link}

[Research Front]
- LOW {one-line signal} [#Research], {source/link}

Repeat signals (theme memo candidates):
- {repeated keyword/topic}
```

Do not create the draft directly. The scheduled-mail sender owns draft creation and sending, directly through the mail API with no browser. Prepare the email above as subject plus HTML body.

#### Step 5b: Delegate sending to the scheduled-mail sender (mandatory, never skip)

Call the scheduled-mail sender with:
```
subject  = "[Signal Scanner] YYYY.MM.DD, today's weak signals"
htmlBody = <body composed in Step 5a format, as HTML>
```

The sender returns a status: `sent`, `skipped (already-sent)`, `failed`, or `unverified`, under its own criteria.
- `sent`: report that the email was sent.
- `failed` or `unverified`: report the returned reason as-is. This skill does not open a browser or retry on its own; retries belong to the sender.

## Boundary with adjacent skills

| Skill | Sources | Target |
|-------|---------|--------|
| **weak-signal-scanner** | Preprints, open source, forums, niche newsletters | Unknown companies, papers, technologies |
| Weekly news curation | General business press, VC blogs | Mainstream VC news |
| Portfolio monitor | Alerts, portfolio tracking | Known portfolio and pipeline |
| Theme memo | Accumulated scanner results | Repeat-signal deep dives |

## Execution checklist

1. Phase 1: fetch the previous two scanner emails, extract the keyword list
2. Phase 2: run at least 12 web searches across sources
3. Phase 3: select 5-10 signals, mark intensity (HIGH/MED/LOW)
4. Phase 4: compare against Phase 1 keywords, tag repeats
5. Phase 5a: compose subject plus HTML body, without creating a draft directly
6. **Phase 5b: call the scheduled-mail sender and confirm the returned status**

## Error handling

- Mailbox lookup fails in Phase 1: skip repeat tagging, start from Phase 2
- **Sender returns `failed` or `unverified`**: report the reason as-is; do not open a browser
- Fewer than 5 signals collected: add 2-3 searches and retry; if still short, send what was collected

## Notes

- Social-media APIs are excluded while access is paid; revisit if that changes.
- Spend the token budget on search and curation, not raw collection.
- On an every-other-day cadence, speed and breadth beat completeness.
