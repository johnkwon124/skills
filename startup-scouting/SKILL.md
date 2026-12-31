---
name: startup-scouting
description: >
  Daily non-funding startup scouting. Detects startups via product launches, partnerships,
  conference appearances, executive hires, and press releases, not funding events. Sectors
  are configured in config.yaml (defaults cover data-center power electronics hardware and
  data-center orchestration software / AI infrastructure). Sources include sector trade
  press, semiconductor and power-electronics publications, analyst newsletters, press-release
  wires, and professional-network posts. Sends results directly by email with no draft left
  behind. Trigger on startup scouting requests or any request to find startups without a
  funding event. Do not confuse with funding-event-based sourcing.
---

# startup-scouting: Daily Non-Funding Signal Detection

Goal: surface startups in configured categories and sub-sectors by catching their public signals. Speed and signal sensitivity are the core value-add.

Read `config.yaml` from the same directory as this SKILL.md; it is a bundled skill asset shipped and synced with this file, never a path on the local computer. It holds categories (each with sub-sectors plus items, keywords, and source tiers), excluded companies, dedup lookback days, and output settings. If the file is missing, stop and report it rather than guessing at sectors or exclusions; never invent config content.

## Rules (apply throughout)

- **No fabrication**: facts only. Never invent funding amounts, team details, customers, or technology claims. Mark unverifiable items "N/A" or omit them.
- **Signal recency gate**: a 7-day rolling base window. A bucket may widen its own window under the thin-bucket rule in Phase 4; tag extended entries.
- **No paywalled content**: skip articles requiring login; free tiers only.
- **Objectivity**: neutral, analytical tone; no positively or negatively biased language.
- **Portfolio exclusions**: load from `excluded_companies` in the config.
- **Dedup**: exclude companies appearing in past scouting emails within the dedup lookback window, unless they carry a new, distinct signal since last appearance.
- **Scope**: catch signals regardless of funding status. A company with no VC backing but a compelling product launch is a valid candidate.

## Signal types (priority order)

1. **Product launch, GA, or beta announcement**: highest value; the company is shipping
2. **Strategic partnership or customer win**: market validation signal
3. **Conference appearance** at major systems, hardware, or ML venues: early-stage flag
4. **Executive hire** (CEO, CTO, VP Engineering from big tech or semiconductors): company-building signal
5. **Technical paper or patent**: pre-product technology signal
6. **Press release** on the major wires: broad catch-all
7. **Professional-network post or company update**: softest signal; include only if substantive

## Phase 1: Config load

1. Read `config.yaml` from the skill directory.
2. Extract all categories; for each, iterate sub-sectors and collect items, primary keywords, signal keywords, and source tiers.
3. Extract excluded companies, dedup lookback days, and the output address.
4. Set the base rolling window: today minus 7 days through today.

## Phase 2: Web search (tiered source queries)

Query by source tier: sector trade press and analyst newsletters first, then semiconductor and power-electronics publications, then press-release wires. Combine sub-sector items and primary keywords with signal keywords (launch, partnership, customer, hire, paper) and constrain to the rolling window. Collect candidate company, signal type, date, and source URL for every hit. If a wire returns zero results, note it in the email and rely on the higher tiers.

## Phase 3: Professional-network signal scan

Reuse the authenticated browser session to scan company pages and founder posts for the configured keywords. If no authenticated session exists, skip this phase and note the exact reason in the email; never attempt credential entry. If no local device is bound to the run at all, note that separately from an auth wall.

## Phase 4: Deduplication, funding buckets, and filtering

1. **Past-sent-email dedup (mandatory)**: search sent scouting emails inside the lookback window and exclude repeats without a new distinct signal.
2. **Base filters**: drop excluded companies, paywalled-only items, unidentifiable company names (never guess from a product or domain name alone), and duplicate signals (keep the most detailed source, cite it once).
3. **Funding-bucket assignment (mandatory)**: bucket each candidate by funding stage or cumulative disclosed funding; unknown funding follows the stage-proxy rules and renders as "N/A, undisclosed".
4. **Minimum-per-bucket rule with window escalation**: each bucket aims for a minimum count; widen that bucket's window stepwise up to 30 days, tagging extended entries. A bucket still short after 30 days delivers what qualifies and states the shortfall in its header. If every bucket is thin, deliver the honest short list with shortfalls stated; never pad.
5. **Within-bucket ordering**: strongest and most recent signals first.

A candidate carrying both a funding event and a non-funding signal is included here and separately flagged for the funding-based sourcing workflow.

## Phase 5: Deep company profile (per candidate)

Build a profile per surviving candidate: tagline, pain point, solution, how it works, competitors, cumulative funding, founders, HQ, and signal summary.

- **Investor verification gate (mandatory)**: no investor name is written until verified from two sources. An unverifiable investor name is dropped; if none verify, write "Undisclosed". An unverifiable lead investor renders as "Lead: unverified". Never guess.
- **Competitors**: derive from the source article context or a Crunchbase competitor section. Unknown or first-mover renders as "Limited direct comps; adjacent: [names]".
- **Cumulative funding**: total disclosed amount; if only the latest round is known, write that and say so. Unknown renders "N/A, undisclosed" and buckets by stage proxy.
- **HQ**: include state or province for the US, Canada, and Australia.
- **Founders**: prior affiliation must come from a professional-network profile or the company About page. Unverifiable background lists name and role only. An unidentifiable CEO is "N/A"; never guess from search results alone.
- **Stage unknown**: mark "Unknown / Stealth" and bucket by the unknown-funding rules.
- **Missing fields**: auto-generate a neutral one-sentence tagline from the solution content when absent; fall back to the category name for a missing sub-sector tag; infer pain point from the solution description but mark the inference; unavailable technical detail renders as "public technical detail limited; confirm in direct conversation".

## Phase 6: Compose and send email

Compose an HTML email to the configured output address with subject `Startup Scouting - [SECTOR NAMES] - [YYYY-MM-DD]`, grouped by bucket with shortfall notes where applicable. Send it through the scheduled-mail sender with a dedup query against recently sent scouting mail, leaving no draft behind on success. If sending fails after the sender's retries, the draft is preserved and the reason reported; this skill does not reopen the browser to force it.

## Phase 7: Scheduled task registration

Register as a daily scheduled task in the morning, offset from other daily sourcing jobs so runs do not collide. The task prompt invokes this skill end to end and reports sent, skipped, or failed status.

## Sector configuration management

Sector additions and edits happen in `config.yaml` only: add categories or sub-sectors with items, keywords, and source tiers, and maintain the exclusion list there. Changes apply from the next run with no skill redeploy.

## Edge cases

- Bucket short after the 30-day window: deliver what qualifies, state the shortfall in the bucket header.
- All buckets thin in a slow week: deliver the honest short list across buckets with shortfalls stated.
- Company name unidentifiable from the signal: exclude; do not guess.
- Duplicate signal from multiple sources: include once, cite the most detailed source.
- Send failure after retries: draft preserved, reason reported, no browser reopening.
