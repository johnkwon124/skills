---
name: research-topic-scanner
description: >
  Deep-research topic scanner running in planning mode only. Each day it scans signal,
  news, and sourcing sources, selects 10 topic candidates, and sends a planning email
  with selection rationale, research direction, sector relevance, and the grounding
  startup facts for each topic: HQ, recent and cumulative funding, and key investors.
  It does not perform research or generate documents; report writing belongs to the
  sector deep-dive skill. Use when asked to run the deep-research scan, pull this week's
  deep-research topics, or send topic candidates, and on the daily automatic schedule.
  When a specific sector or technology topic is named with a report request, or a topic
  number is chosen from the plan email, use the sector deep-dive skill directly instead.
  A report on a single company or single technology bet belongs to the pitch-research
  skill.
---

# research-topic-scanner: Deep-Research Topic Scanner

This skill owns **planning mode only**. It scans topic candidates and sends a daily planning email; actual research and DOCX report writing belong to the sector deep-dive skill, which writes insight into body prose without tables or colour insight boxes and covers companies more broadly.

Automatic scheduled runs always follow the planning procedure below.

## Planning mode (automatic, daily 9 AM Pacific)

Scan sources, select 10 topic candidates, send the planning email, and end. **No research, no DOCX generation. End immediately after sending.**

### Step 0: Duplicate-send check

Search the mailbox for today's planning email by subject and recency. If a result contains today's date in the subject, end immediately and report that today's plan already exists and the run ended to prevent duplication. Otherwise proceed to Step 1.

### Step 1: Topic candidate collection

**Source A: signal-scanner email.** Search the mailbox for emails from the past 7 days with signal-scanner subjects. Extract topics that recur or are strongly signalled.

**Source B: news and sourcing email.** Search the past 7 days for weekly news, news update, companies-to-source, or startup-scouting subjects. Extract topics relevant to the focus sectors: Agentic AI, Data Center, Energy, AI Infra, Climate.

**Source C: directly specified topics.** Search for a dedicated topics email; when it exists, include those topics at high priority.

**Extract grounding startup facts at the same time:** when a startup grounds a topic, pull these items from the source email text itself, where they already appear in table cells or card blocks:
- HQ location
- Recent round: type, date, amount, and valuation when confirmable
- Cumulative funding, within the confirmable range
- Key investors, lead investor first

These values already sit in the sourcing emails' stage, amount, HQ, and investor fields, so run no new web search at this step. Values absent from the source are marked N/A in later steps, never estimated or invented.

If the mailbox is unavailable, select 10 candidates directly from current sector trends, with every grounding startup item marked N/A.

### Step 2: Top 10 topic selection

Evaluate on three criteria and select the top 10:
1. **Cross-source recurrence**: appearing in multiple sources at once ranks higher
2. **Sector fit**: belongs to Agentic AI, Data Center, Energy, AI Infra, or Climate
3. **Timeliness**: a new inflection in the past 2-4 weeks, such as a regulation announcement, large funding, or technology announcement

Prepare four items per topic:
- **Topic name** (short) plus a sector tag from the five focus sectors
- **Selection rationale and background** (3-4 sentences): why it matters now, which signal it came from, market or technology context
- **Research direction and outline** (2-3 sentences): which questions to dig into, which data to secure
- **Grounding startup facts**: for every startup cited as grounding, company name, HQ, recent round with date, amount, and valuation when possible, cumulative funding, and key investors with the lead marked. List all of them when a topic has several. **Use only values from the source emails scanned in Step 1; never supplement with new web search at this step. Mark absent values N/A, never estimate.**

### Step 3: Plan email (build, then delegate sending)

Compose subject plus HTML body; never create a draft directly, because the scheduled-mail sender owns draft creation and sending.

- To: the principal's mailbox, the sender's default
- Subject: `[Deep Research Plan] YYYY-MM-DD | 10 topic candidates`
- HTML body only; never a plain-text body parameter
- The whole body is written in the principal's report language, with no bilingual duplication

HTML body structure, inline styles only because mail clients strip style blocks:
- A meta header bar: topic count, source count, planning mode, generation timestamp
- Title and one instruction line: reply with topic numbers to start research immediately through the sector deep-dive skill; multiple selections allowed
- A topic index table: number, topic name, sector badge with a per-sector colour, one-line core background; alternating row shading
- Per-topic detail blocks, repeated for topics 1-10: topic header with sector badge; a selection-rationale block with a strong left border; a neutral grounding-startup table with company, HQ, recent round, cumulative funding, and key investors columns, one row per cited startup and N/A for absent values; a research-direction block with a lighter border
- A footer: reply with topic numbers to begin, multiple selections allowed, no automatic research without a selection, plus source and generation lines

**Delegate sending to the scheduled-mail sender; never end in draft state.** Draft creation, sending, send verification, and retry belong entirely to the sender, which sends directly over the mail API with no browser. Hand over only the subject and HTML body built above.

The sender returns a status: `sent`, `skipped (already-sent)`, `failed`, or `unverified`, judged by its own rules. On failed or unverified, report the reason as returned. This skill never opens a browser.

**Planning mode ends here. No research proceeds.**

## Handoff after topic selection

When the user replies with a topic number from the plan email, or directly names a topic for deep research in conversation, this skill no longer researches or writes itself. Instead:

1. Hand over the selected topic name, sector tag, selection rationale and background when present, research direction and outline, and grounding startup facts, organized as they are.
2. Call the **sector deep-dive skill** for actual research and DOCX plus PDF report writing. When the target narrows to one specific company or one technology bet, hand off to the **pitch-research skill** instead.
3. Email sending follows each receiving skill's own deliverable rules. This scanner never sends a separate insight email of its own.

## Execution checklist

Planning mode:
- [ ] Duplicate-send check
- [ ] Three sources collected, with grounding startups' HQ, funding, and investor facts extracted from source text at the same time
- [ ] Top 10 topics selected: name, sector tag, rationale and background, grounding startup facts, research direction and outline
- [ ] Every unconfirmed grounding value marked N/A, no estimates
- [ ] Sender return status confirmed: sent, skipped, failed, or unverified
- [ ] Stop; no research proceeds

On topic selection:
- [ ] Judge whether the target is a whole sector or technology, or a single company or bet
- [ ] Hand off to the sector deep-dive or pitch-research skill
- [ ] This skill writes no report itself

## Error handling

- Mailbox unavailable: search recent workspace files, or ask the user for topics directly
- Sender returns failed or unverified: report the reason as returned; never open a browser or retry independently
- Local save failure: back up to the outputs directory and report the path
