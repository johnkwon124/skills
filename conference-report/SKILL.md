---
name: conference-report
description: "Generates a professional conference participation report as a DOCX. Use whenever a user attended a conference and wants a structured internal document: sector theme diagnosis, session deep dives with analytical insight, session briefs for sessions not attended, VC and startup meeting notes, and a conclusion with investment implications. Works for any conference, from energy and infrastructure summits to large technology and climate events."
---

# conference-report: Conference Participation Report

## Overview

This skill turns conference attendance records into an **analysis-centred DOCX report**. Beyond relaying content, it adds critical evaluation and insight for each session.

**Tone principle**: the report is written in a first-person personal observation tone, as if the attendee organized what they saw and experienced on the spot. It must never read as a third-party summary written on their behalf. See the tone rules below.

**Input principle**: never bulk-load every file. Phase 0 classifies files by type, and only needed files are loaded sequentially after user confirmation.

**Web search hard caps**: per-section caps are mandatory. Never exceed them.

## Report structure (fixed)

| Part | Title | Description | Omit when |
|------|-------|-------------|-----------|
| I | Sector Theme Diagnosis | Sector direction diagnosis from an investment viewpoint | Never (required) |
| II | Session Deep Dive | Attended sessions: recap, analytical insight, web supplementation | No attended sessions |
| III | Sessions Not Attended | Key messages and recent-trend summaries | No such sessions |
| IV | Meeting Notes | VC and startup meeting cards | No meetings |
| V | Conclusion | Investment implications and follow-up actions | Never (required) |

**Page target**: no fixed value. It follows naturally from attended sessions x 1.5 pages, plus Part I (2 pages), Part IV (meetings x 0.5 pages), and Part V (1 page).

**Omission guidance**: when the user explicitly asks to delete or omit a part, such as unattended sessions, follow-up actions, long-term watch points, or a priority column, the user's instruction overrides the fixed structure. The structure is a default, not a checklist that must be filled.

## Web search hard caps (mandatory)

| Section | Search purpose | Cap |
|---------|----------------|-----|
| Part II (attended sessions) | Verify uncertain figures and claims, fill missing background | Max 2 per session |
| Part III (unattended sessions) | Recent one-year trend on the topic | Max 1 per session |
| Part IV (meetings) | Startup funding status, VC portfolio confirmation | Max 1 per meeting |
| Parts I and V | Synthesis from collected information | No additional search |
| **Total cap** | | **Sessions x 2 + meetings x 1 + 5 (unattended sessions)** |

## Phase 0: Input triage and file classification

### 0-A. Confirm metadata
Do not re-ask items that are clear from conversation context. Ask only for missing items.

Required: conference name, dates, location; firm name; report language (default English); workspace folder path.

### 0-B. List files and assign types
List the workspace folder's document, text, and PDF files, present the list to the user, and confirm type assignments:

```
[File list]

Please confirm each file's type:
[A] Transcript, attended-session source record -> Part II
[B] Notes or memo, unattended-session notes -> Part III
[C] Meeting memo, VC or startup meeting -> Part IV
[D] Agenda, reference (used in Parts I and III)
[E] Exclude

Reply in the form "1-A, 2-A, 3-C, 4-D".
```

Read files only after the user confirms assignments.

### 0-C. Additional confirmation (ask if missing)
- Startup meeting company list, extracted from files if absent
- VC and investor meeting counterpart list
- Portfolio company list, for badge marking

## Phase 1: File reading (sequential by type)

Read files classified by type, never all at once. Extract paragraph text from DOCX transcripts and notes; extract page text from PDF agendas, capped at the first portion needed. Reading principle: read each file once and proceed; never re-read the same file.

## Phase 2: Section content generation

### Part I: Sector Theme Diagnosis
Synthesize all collected session information: transcripts, notes, and agenda. **No additional web search**; judge only from inputs already secured.

Write: the direction this conference implies for the sector (1-2 pages); 3-5 recurring core keywords or themes with grounds; where the discussion direction changed versus last year, when agenda information exists; investment implications, meaning which technology or business areas draw concentrated interest. Write this part in first-person observation tone too.

### Part II: Session Deep Dive (attended sessions)
Each session uses a three-block structure.

**Session Recap**: organize the session's core argument from the transcript: the speaker's main claims, data and cases presented, and Q&A highlights when present. Follow the session's logical flow rather than listing points, in the voice of recalling what was heard in the room.

**Gap Fill** (only when applicable): supplement uncertain or under-grounded transcript claims, or needed background, by web search, **max 2 searches per session**. State supplemented content with its source. When search results conflict with a transcript claim, present both sides.

**Analytical Insight**: evaluate the session critically from a VC investment viewpoint. In a second-language report the block title may become a natural first-person phrase; in English keep the "Analytical Insight" title but write in first-person observation voice ("What struck me was...", "I came away thinking...").
- Logical strengths and weaknesses of the speaker's claims
- Gaps versus market reality, when present
- Points or risks worth watching from an investment viewpoint
- How the session connects to the sector's overall direction

Writing standard: keep an objective viewpoint and restrain biased adjectives. Judge from transcript content and web results, marking inference as inference, while holding the first-person tone. Objectivity and first-person voice do not conflict: the grounds of judgment stay objective, the phrasing that reaches it is personal.

### Part III: Sessions Not Attended
From the agenda or user notes, organize noteworthy sessions not attended. For each: session title and speaker from the agenda; a summary of the topic's core trends over the past year from **one web search**; and one or two sentences on why the session matters from an investment viewpoint.

Writing principle: the session was not seen directly, so concentrate on search-based facts. Write no speculative content. When the user asks to delete this part, delete it entirely at once and renumber following parts naturally.

### Part IV: Meeting Notes

**Startup card** fields: company name; sector and technology; CEO name and background; core technology; differentiation versus competitors; funding round, amount, year, and lead investor; investors; discussion topics; next step. Portfolio companies carry a "Portfolio Company" badge in the sector line.

**VC card** fields: firm name; contact name and title; AUM, stage, and focus; recent portfolio; discussion; next step.

Web search: **1 per meeting**, limited to confirming funding information or VC portfolio. Remove fields with no public information; placeholders are prohibited.

For companies encountered only at booths or exhibitions rather than in one-to-one meetings, a separate exhibitor overview table may replace startup cards: company name, business, funding status, thesis fit. Include no priority or ranking column unless the user asks; priorities read better woven into the Conclusion's investment implications.

When a pipeline duplicate check is needed, search the deal database for exact company-name matches; companies with an existing exact record are excluded from the exhibitor list regardless of record age, since re-listing companies already known to the pipeline is pointless.

### Part V: Conclusion
Synthesize everything collected. **No additional web search.**
- Investment implications from this conference, by sector
- Short-term follow-up actions: meeting follow-ups, additional review targets
- Medium- and long-term watch points

Follow-up actions and watch points are removed immediately when the user asks; the Conclusion stands on investment implications alone.

## Phase 3: Structure gate (mandatory)

Before content generation, report the structure to the user and receive approval:

```
[Report structure proposal]

Conference: [name]
Included parts:
  - Part I   Sector Theme Diagnosis (about 2p)
  - Part II  Session Deep Dive, [N] sessions (about [N x 1.5]p)
  - Part III Sessions Not Attended, [N] (about [N x 0.5]p)
  - Part IV  Meeting Notes, [N] startups / [N] VC meetings (about [N x 0.5]p)
  - Part V   Conclusion (about 1p)
Omitted parts: [none / section]
Estimated total length: about [N]p
Report language: [English / second language]

On approval, DOCX generation begins.
```

Proceed to Phase 4 only after approval. On change requests, reflect them and re-report. Never generate the DOCX without approval.

## Phase 4: DOCX generation

Use the document scaffold helpers when present: heading levels, body and run builders, bullets and sub-bullets, spacing, page breaks, callouts, section dividers, startup and VC cards, and the document builder. If the scaffold is missing, for example when only the skill file synced without its scripts folder, load the general document skill and define the same helpers directly inside the report script. The structure, tone, and verification rules of this skill apply either way.

Each Part II session follows the three-block pattern: session title, Session Recap, optional Gap Fill, Analytical Insight.

Metadata: firm name, conference name and theme, dates, location, attendee name and title, report date, output path. Path principle: insert the actual paths fixed in Phase 0; leave no placeholder path in the final script.

Execution: install the document package only when missing, syntax-check the report script, then run it. Common errors to guard: undefined elements in arrays from double commas; apostrophes inside single-quoted strings, fixed by double quotes; solid shading rendering breakage, fixed by clear shading; percentage table widths, fixed by fixed-width units.

## Phase 5: Verification

### 5-A. Page count estimate
Estimate pages from total paragraph and table-cell characters at about 2,500 characters per page, and report estimated pages, table count, and non-empty paragraph count.

### 5-B. Mechanical scan plus fact-gate review (mandatory)

**(1) Mechanical scan for banned expressions**, by grep with no model involvement: transcript references, "the speaker said", "as an AI", "this report", hype words such as "groundbreaking" and "revolutionary", and the long dash character. All counts must be zero.

**(2) Fact-gate review of people, figures, and source conflicts**: self-checking in the same context does not block hallucination survival, so run the document-fact-gate pipeline. If the gate is unavailable in the session, spawn a fresh-context subagent receiving only original sources and run the same procedure. Pass: the report DOCX path, original sources (transcript and note files, cited web URLs), the conference date as reference date, and generic mode. This tier does not block, but the call itself is mandatory.

The fresh-context verifier re-grounds claim by claim:
1. **People**: re-confirm speaker names, titles, and affiliations against professional profiles, company IR, or the conference site, including speech-recognition name distortion.
2. **Figures**: confirmable from a primary source, explicitly marked as a speaker claim, or deleted. Citations of authoritative institutions require re-confirmation against the actual publication.
3. **Source conflicts**: when a transcript claim and web results conflict, confirm both sides are presented.
4. **Paraphrase drift**: session statement strength is not promoted in the body, such as "in discussion" becoming "confirmed", and rewriting into first-person tone has not distorted what the speaker actually said, such as flipping a statement's nuance to its opposite.
5. **Speaker identity estimation**: when speech recognition distinguishes speakers only by number, different statements are not asserted as the same person's. When uncertain, leave the uncertainty itself in the sentence.

After the fail-closed merge, re-run 5-A. At most 2 rework loops; if unresolved, stop and report to the user.

## Output tone and expression rules (mandatory)

### First-person personal observation tone (required)
The report must read as a personal record the attendee organized from what they experienced that day. Analytically accurate but third-party-consulting in tone is a failure.

- Do not uniform sentence endings into third-party analysis-report phrasing such as "is judged to be" or "appears to be"; repeated, that pattern is itself a strong AI or ghostwriting signal.
- Mix in personal impression and experience phrasing naturally: "What struck me most was...", "I came away thinking...", "that stayed with me", "honestly, it felt like...". No excessive colloquialism, emoji, or playfulness; the register stays that of a VC professional's report.
- Session recaps go beyond quoting that a speaker said something; they follow the flow the attendee actually felt while listening in the room.
- In a second-language report the Analytical Insight title may become a natural first-person phrase; in English keep the title and write the narration in first-person observation voice.
- **Caution**: first-person conversion must never damage factual accuracy, quotation, or figures. Never flip a speaker's nuance or assert different speakers' statements as one person's to make the tone natural. When speaker identity is uncertain, leave that uncertainty inside the first-person sentence.
- Reports converted to this tone get especially close paraphrase-drift and speaker-identity checks in Phase 5-B.

### AI detection target
- **Target score: 20% or below**, a naturally human tone
- Plain, easy English; restrain needlessly ornate adjectives and adverbs
- Never repeat the same sentence structure, such as starting every paragraph the same way
- Mix short sentences with longer analytical ones; uniform length is an AI signal

### Banned expressions (remove all from output)
- Transcript references: "according to the transcript", "based on the recording", "from the audio"
- AI-generation signals: "this report was generated", "as an AI", "based on the input provided"
- Meta-narration: "in this section we will discuss", "this report covers", "the following sections present"
- Abstract cliches: "in today's rapidly evolving landscape", "in an era of unprecedented change", "navigating complexity"
- Excessive hype: "extremely groundbreaking", "revolutionary", "game-changing"
- The long dash character; substitute commas, periods, or parentheses

### Natural tone guide
- Carry speaker statements with the speaker's name and a fitting verb, never "the speaker said" phrasing.
- Present figures with context, for example a terawatt-hour figure compared with a country's annual demand.
- Insight sentences observe rather than assert, combined with the first-person personal voice above.

## Analysis voice principles

Body text containing investment judgment is written as judgment the investor reached by seeing and analysing directly, never as a worker reporting to the investor or an audit report listing what was and was not confirmed.

- Conclusion first, grounds after. Each item runs fact, meaning, judgment.
- Never write absence narration in the body: "unconfirmed", "could not be confirmed", "confirmation needed", "written confirmation", "could not review". Analyse what the fact means for the investment decision and write the conclusion.
- For genuinely unknown items, state the assumption and how the conclusion changes if it is wrong, and move the item to closing conditions or post-investment tasks when needed. Each request item carries the consequence if unsatisfied.
- No internal-label boxes or shaded boxes; box content rises to the first-sentence conclusion of each section.
- Instead of a company-claim versus diligence-result comparison table, use per-metric analysis tables with interpretation included.
- No internal filenames, versions, or working-material labels in body text or footnotes. Calculated values are stated assertively, marked "our calculation" only where needed. Footnotes name the material's nature, such as management meeting or company-provided financials.
- When revising an existing report to this voice, change wording only, never figures, facts, or investment terms. Count prohibited expressions before and after, and run fact comparison plus voice review at least twice.

## Quick Recap Mode (optional)

When the user explicitly asks for a quick recap or a 2-3 page summary, run a lightweight mode instead of the full five phases.

| Item | Full mode | Quick Recap Mode |
|------|-----------|------------------|
| Phase 3 gate | Mandatory structure approval | Skipped; the user already specified length and tone |
| Part structure | Full Parts I-V | Single flow: Sector Takeaway, Session Briefs, Implications |
| Per-session length | Recap, gap fill, insight blocks, about 1.5 pages | Single paragraph of about 80-120 words ending in a one-line critical line |
| Web search cap | Sessions x 2 | Sessions x 1, ambiguous points only |
| Length | Decided naturally | Fixed 2-3 pages; user instruction wins |

The output tone rules, including first-person observation tone, and Phase 5 verification (mechanical scan plus fact-gate review) apply identically in Quick Recap Mode.

## Content writing principles

1. **No placeholders**; remove items whose information cannot be confirmed.
2. **Statistics and figures are source-based**; publicly confirmable information only, with sources stated.
3. **Unbiased tone**; restrain positive and negative biased adjectives, keep an analytical viewpoint.
4. **Mark inference**; when Analytical Insight contains judgment rather than fact, distinguish it as judgment or possibility.
5. **Report language** follows the language confirmed in Phase 0; default English.
6. **Section independence**; each part is understandable read on its own.
7. **Portfolio companies** carry a Portfolio Company badge on the startup card.
8. **No mere relay, insight required**; a recap reconstructs the session's logical flow rather than summarizing the transcript, with 1-2 sentences of critical comment woven in naturally at each session's end: evaluation against market reality, weaknesses in the speaker's claims, investment implications.
9. **First-person personal observation tone** across the whole report, as if the attendee wrote it directly.

## Orchestration

When a conference report request arrives:
1. Pre-collect conference metadata, file paths, meeting list, and report language from the conversation or confirm with the user.
2. Run Phases 0-2: file classification, type-by-type reading, section content generation.
3. **Gate**: report the Phase 3 structure proposal and receive approval. No DOCX generation without approval.
4. Run Phases 4-5 after approval: DOCX generation, mechanical scan, fact-gate review.
5. Final report with the deliverable link.

## Checklist

- [ ] Phase 0-B: file list presented, user type assignments confirmed
- [ ] Phase 0-C: meeting list and portfolio companies confirmed
- [ ] Phase 1: sequential type-by-type file reading complete, no bulk load
- [ ] Phase 2: web search hard caps respected, no section over cap
- [ ] Phase 3: structure proposal approved before DOCX generation (skipped in Quick Recap Mode)
- [ ] Phase 4: real paths inserted with no placeholders, syntax check passed, executed
- [ ] Phase 5-A: page count estimate confirmed
- [ ] Phase 5-B: mechanical scan (banned expressions plus long dash) and fact-gate review (people, figures, source conflicts, drift, speaker identity) complete
- [ ] Tone check: AI detection 20% target, zero banned expressions, first-person observation tone reflected
- [ ] Deliverable saved in the workspace folder with link provided

## Claim-level review

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved. Interpretation, outlook, and opinion sentences are excluded from fact review and checked for logic only.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
