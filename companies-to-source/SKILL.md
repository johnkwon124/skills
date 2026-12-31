---
name: companies-to-source
description: >
  Daily deal sourcing pipeline. Scans mailbox newsletters plus TechCrunch, PRNewswire,
  Crunchbase, and sector blogs across Agentic AI, Data Center, Energy, AI Infra, and
  Climate. Sends a structured email with company, sector, stage and amount, HQ,
  investors, a second-language description, CEO, and professional-profile columns.
  Excludes companies already listed in past-30-day sourcing emails, so there is no
  carryover noise. Runs automatically each morning. Trigger on any request to surface
  startups for deal flow, however loosely phrased, such as asking which companies to
  look at this week.
---

# Companies to Source: Daily Deal Sourcing Workflow

## Rules (apply throughout all phases)

- **No fabrication**: report only confirmed, publicly available facts. Never invent
  funding amounts, valuations, investor names, or CEO information. If unverifiable,
  mark "N/A".
- **Recency gate**: include only companies with news from the past 14 days. Older items
  are excluded unless the user explicitly requests a broader window.
- **No paywalled content**: skip articles requiring login or subscription.
- **Objectivity**: neutral, analytical tone. No positively or negatively biased
  language.
- **Portfolio exclusions**: companies already in the principal's portfolio are excluded
  from all results. Maintain that exclusion list outside this skill and check it on
  every run.
- **Carryover dedup**: companies that appeared in the principal's own sourcing emails
  in the past 30 days are excluded from the new list unless they have a new round, new
  major news, or a new strategic update since the last appearance. See Phase 3,
  Step 3a.
- **Email equals companies only**: the email this skill sends is a company list for
  scanning on a phone, not a research memo. It contains only per-company facts (Phase 5
  fields). It never contains dedup methodology, source-count tallies, sector-gap
  commentary, data-integrity disclaimers, or any other narration of how the scan was
  run. That belongs only in the chat-facing reply to the user, never in the email body.
  See Phase 6.

## Focus sectors

1. **Agentic AI**: autonomous AI agents, multi-agent orchestration, AI-native
   workflows.
2. **AI Infrastructure**: model training and inference hardware, MLOps, AI-specific
   networking.
3. **Data Center**: colocation, liquid cooling, power delivery, data-center
   construction, grid interconnect.
4. **Energy**: grid-scale storage, geothermal, small modular reactors, power
   electronics, battery energy storage systems.
5. **Climate**: industrial decarbonization, carbon capture, green hydrogen,
   sustainable materials.

## Phase 1: Mailbox newsletter scan

Search the principal's mailbox with one consolidated query: messages from the last 14
days mentioning a funding round (Series A, Series B, seed round, raised, funding) and a
focus-sector term (AI, data center, energy, climate, agentic, infrastructure),
restricted to known newsletter and wire senders (for example TechCrunch, Crunchbase,
Axios, StrictlyVC, Heatmap, Canary, The Information, VentureBeat, PRNewswire) or the
updates category.

Thread processing:
1. Scan subject lines and snippets first; skip threads clearly unrelated to funding or
   startups.
2. Open only the top 10 most relevant threads in full.
3. Extract: company names, funding rounds, investor names, CEO and founder mentions,
   source, date, and HQ city and country if mentioned.

## Phase 2: Web search

Run three consolidated searches, not many individual site queries. Substitute the date
14 days before today, in YYYY/MM/DD format, as the after-date bound.

- Search 1, AI and Data Center: TechCrunch, Crunchbase News, or PRNewswire; round terms
  (Series A, Series B, seed round); topic terms (AI agent, agentic, AI infrastructure,
  data center, liquid cooling).
- Search 2, Energy and Climate: TechCrunch, Heatmap, Canary Media, or PRNewswire;
  round terms (Series A, Series B, seed round, raises); topic terms (energy, climate,
  geothermal, grid storage, carbon capture, green hydrogen).
- Search 3, broad sweep: Crunchbase News; Series A or Series B; topic terms (AI, data
  center, energy, climate, clean tech, infrastructure).

For any result with insufficient detail in the snippet, fetch the article to extract
full company and funding information including HQ city and country. Limit fetches to
the five most promising articles.

## Phase 3: Deduplication and filtering

### Step 3a: Past-30-day carryover dedup (mandatory)

Before merging Phase 1 and Phase 2 results, build an exclusion set of companies
already covered in the principal's own past sourcing emails.

1. Search sent mail for messages with the sourcing-email subject from the past 30 days.
2. For each thread, extract company names from the card list (or, for older emails in
   a table format, from the company column). Build the previously-listed set.
3. Exclude any candidate in that set unless it has a new round, new major news, or a
   new strategic update since the last appearance (for example, ExampleGrid closing a
   Series B after an earlier Series A listing).
4. Keep the dedup list and reasoning for the chat-facing summary only. Never put it in
   the email; the email is companies only.

### Step 3b: Filter

Merge Phase 1 and Phase 2 results, apply Step 3a exclusions, then apply filters.

Include: focus-sector match; Seed through Series C; at least one named institutional
investor.
Exclude: principal's portfolio companies; already listed within the past 30 days
(Step 3a); product launch, partnership, or customer-win news; news older than 14 days;
outside the focus sectors.

Target 5-15 net-new companies after dedup. Do not pad with carryovers to hit a target
count. If fewer than five net-new companies pass, send the smaller list as-is; the
slow-week note goes in the chat reply, not the email.

If more than 15 net-new companies pass, prioritize by: (1) recency, most recent first;
(2) funding size; (3) top-tier VC participation.

## Phase 4: CEO professional-profile lookup (top 10 only)

For the top 10 companies in the filtered list, try to find the CEO's
professional-network profile URL. For companies ranked 11-15, mark the profile "N/A"
unless the URL was already visible in Phase 1-2 article content.

Search per company for the CEO's full name plus company name restricted to profile
pages, or, if the CEO name is unknown, the company name plus "CEO" restricted the same
way. Record the URL only if name and company are both confirmed in the search snippet.
Do not visit the profile URL directly. If unconfirmed, mark "N/A".

## Phase 5: Field compilation

Compile these fields per company as a working scratchpad (Phase 6 defines how they
render): number, Company, Sector, Stage, Amount, HQ, Key Investors, Description,
Insight, CEO, CEO Professional Profile, Date.

Field definitions:
- **Sector**: exact label from the five focus sectors. Use a dual tag (for example
  "Energy / Data Center") only when both apply equally.
- **Stage**: Seed, Pre-A, Series A, Series B, Series C, or Undisclosed. For combined
  rounds, state the combined total explicitly.
- **Amount**: exact as reported, for example "$25M". Include valuation in parentheses
  if reported, for example "$75M ($425M pre)" or "$100M / $2B val". "N/A" if
  undisclosed.
- **HQ**: city and country, for example "San Francisco, USA", "Stockholm, Sweden", or
  "Singapore" for a city-state. "N/A" if not publicly identifiable.
- **Key Investors**: up to six named lead or notable investors. Mark the lead with
  "(lead)" or "(co-lead)". Include notable named angels in parentheses. "N/A" if none
  public. If an investor affiliated with the principal's firm appears, say so directly
  in that company's Insight field: a conflict-of-interest signal is company-specific
  content, not process narration, so it stays in the card.
- **Description**: in the principal's second language only. Two short bullet points,
  one fact per bullet, no marketing language. First bullet: core business. Second
  bullet: differentiator or traction. Fictional illustration of the shape: bullet one
  names the product category, bullet two gives cumulative funding and a notable
  backer.
- **Insight**: one short analytical line (about 25 words or fewer) in the principal's
  second language: why the company matters from the firm's viewpoint, what category
  signal it represents, and how it connects to the thesis. No hedging or meta
  phrasing. Fictional illustration: "Valuation doubled in five months; signal that the
  agentic web layer is entering its capex phase."
- **CEO**: full name, or "N/A" if not publicly identifiable.
- **CEO Professional Profile**: full URL, or "N/A" if not confirmed.
- **Date**: funding announcement date in "MMM DD" format, for example "Apr 30".

Sort by most recent funding date first.

## Phase 6: Send email

### Step 6a: Build subject and HTML body

Do not create a draft yourself; the scheduled email sender creates the draft and sends
it in Step 6b. Build only the subject and HTML body.

- **Subject**: "Companies to Source - [YYYY-MM-DD]". If a second send is genuinely
  needed the same day (a manual re-run after the morning auto-run already sent that
  date's email, and the re-run finds new companies not in the morning send), the
  sender's sent-based dedup guard will see the identical subject as already sent and
  skip it; that is by design. In that one case only, append a differentiator such as
  "(additional)". If the re-run finds nothing new, let the plain subject be skipped;
  do not force a duplicate send.
- **HTML body**: mobile-first, one stacked card per company, no process narration
  anywhere in the body. A single column reads the same on a narrow phone screen as on
  desktop; nothing shrinks into unreadable multi-column tables. Layout, top to bottom:
  - Header band (dark navy #1B2340, rounded top corners): "Companies to Source" title,
    then the full weekday, month, day, and year, with the count of new companies
    emphasized.
  - One card per company, most recent date first, white background with light borders:
    company name (bold, navy) on the left and amount (bold, green #1D9E75) right-aligned
    on the same line; valuation line in small gray text only if reported; a sector
    badge and a stage badge (small rounded labels, one color per sector and per stage)
    with the date floated right in small gray text; HQ in bold followed by lead
    investor marked "(lead)" and other investors; the two description bullets; the
    insight line in a tinted callout box with a left accent border; CEO name, with a
    small profile button linking to the professional profile only if confirmed,
    otherwise omitted.
  - Footer band (dark navy, rounded bottom corners): next run weekday, date, and time.
- If net-new is zero for the day, send a single short card saying so in one line
  instead of the per-company layout, still with no dedup or methodology explanation.

### Step 6b: Send via the scheduled email sender

Draft creation, sending, send verification, and retry are owned by the scheduled email
sender, which sends directly through the mailbox API. This skill only builds the
subject and HTML body and hands them off; it never creates a draft or drives a browser
itself. The sender returns a status (sent, skipped as already-sent, failed, or
unverified), defined by the sender's own rules; this skill just relays it.

After the sender returns, tell the user in chat (not in the email): what was sent, how
many net-new companies, which sectors, how many carryovers were excluded and why, and
any slow-week or sector-gap notes. All process detail lives in the chat reply only.
For skipped or failed results, relay the reason as returned.

## Phase 7: Scheduled task registration

Only on the first run, or when the user explicitly requests schedule setup. Check for
an existing task before creating one; if already active, skip and confirm to the user.
Schedule: daily at 6:00 AM Pacific Time. The scheduled prompt runs this skill, inserts
today's date, and sends the email directly to the principal's mailbox rather than
leaving a draft.

## Edge cases

- Mailbox scan returns nothing: skip Phase 1, rely on Phase 2, and mention it only in
  the chat reply, not the email.
- Fewer than five net-new companies after dedup: send the smaller list as-is, note the
  slow week only in chat, and do not pad with carryovers.
- Carryover with new news: re-include it, with a short note folded into that company's
  Insight field (for example noting the follow-on round date), not a separate notes
  block.
- CEO unidentifiable: mark CEO name and profile "N/A". Do not guess.
- HQ unidentifiable: mark HQ "N/A". Do not guess the country from the investor base.
- Funding undisclosed: mark Amount "Undisclosed". Do not estimate.
- Duplicate from multiple sources: include once, cite the most detailed source (in the
  chat reply if asked, not in the email).
- Outside focus sectors: exclude regardless of funding size.
- Scheduled sender returns failed or unverified: relay the reason as returned. This
  skill does not open a browser or retry on its own.
