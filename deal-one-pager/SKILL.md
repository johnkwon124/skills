---
name: deal-one-pager
description: >
  Generates a deal introduction one-pager for a pipeline meeting package. From web research
  plus an optional meeting transcript, produces a DOCX one-pager structured as Market Pain
  Points, Solution, How It Works, Funding, Founders, and Key Milestones. Generation is
  source-locked through a claims ledger, and review runs through the document-fact-gate
  pipeline: mechanical lint, fresh-context verification, and fail-closed merge. Use when
  asked for a one-pager, deal introduction material, a pipeline meeting package, or a
  company intro; when a new deal joins the weekly pipeline meeting agenda; when a
  transcript or meeting note is attached with a request to turn it into a one-pager; or
  for a CEO-report deal summary or externally shareable company introduction. A meeting
  note is an internal post-meeting record faithful to the transcript; a one-pager is a
  structured, externally distributable summary prepared before the meeting or at pipeline
  registration.
---

# deal-one-pager

## Overview

A structured company introduction prepared whenever a new deal enters the pipeline. Section structure and review criteria are fixed; the core purpose is blocking date and personnel errors before they ship.

**Source-locked generation** moves the defence line from review time to generation time. During research, every fact is recorded in a claims ledger with a source pointer, and generation may use only claims in the ledger. Review is not a self-checklist: it runs through the document-fact-gate pipeline of mechanical lint, fresh-context verification, and fail-closed merge.

Common principles:
- Length: 1 to 1.5 Letter pages, not cramped, with generous margins
- Language: English, natural and concise prose mixed with bullets
- Figures carry a source or a "(Company-stated)" tag. Invented figures are absolutely prohibited
- Relative date expressions ("this summer", "this year", "next year") are always converted to absolute years anchored on the meeting date
- Personnel information verified more than 2 years ago is removed; co-founders only are kept
- **A factual claim not in the ledger cannot appear in the body**; omission is the default
- DOCX format follows the output format spec below

## Step 0: Collect inputs

```
Required:
  - Company name
  - Meeting date (essential for date review; if missing, always ask)

Optional (use first when present):
  - Transcript or meeting notes
  - Sector hint
```

Without a meeting date, do not proceed. Ask for it in one line.

## Step 1: Research and claims ledger

Additional sources specific to the one-pager:
- Founder professional profiles, recent career only, with current employment confirmed
- Recent funding round announcements, within 6 months first
- Official customer and partnership announcements

When a transcript exists:
- Extract figure and date statements into the ledger
- Flag every relative date expression
- Confirm titles and names against current professional profiles

### Claims ledger: the core of source locking

Record **every factual claim** found during research in a claims ledger file in the working folder; it is handed to the verifier as-is in Step 4.

```
| ID | Claim (verbatim, no strength change) | Source | Source date | Note |
|----|--------------------------------------|--------|-------------|------|
| S1 | Series A $30M, closed 2025-11 | TechCrunch URL | 2025-11 | |
| S2 | "we're in discussions with two hyperscalers" | Transcript 12:40 | Meeting date | In discussion, not a contract |
| S3 | CEO Jane Doe, formerly battery team at a large EV maker | Profile URL | Confirmed 2026-05 | Current role confirmed |
```

Recording rules:
- Preserve the source's expression strength exactly; never promote "in discussions" to "partnership"
- Figures carry their source; company statements are noted "(Company-stated)"
- Personnel information from sources over 2 years old is marked [STALE] in the ledger and barred from the body
- Relative dates are recorded converted to absolute years anchored on the meeting date, with the original wording kept in the note

## Step 2: Content pre-approval

Before DOCX generation, submit an outline for approval:

```
Section structure confirmation:
 1. Market Pain Points, [item count]
 2. Solution, [core value proposition in one line]
 3. How It Works, [number of technical steps]
 4. Funding, [round count, total]
 5. Founders, [people included, source years]
 6. Key Milestones, [year range]

 Ledger claims: [N]
 Date conversions: [list]
 Personnel flags: [remove/keep decisions]
 On approval, DOCX generation begins.
```

## Step 3: DOCX generation (source-locked)

**Generation constraint**: every factual claim in the body (figures, dates, people, contracts, technical specs) comes only from ledger entries. When a needed claim is not in the ledger there are exactly two options: return to Step 1, find a source, and register it; or omit the claim. Interpretation, comparison, and implication (SYNTHESIS) never mix with a factual claim in one sentence.

### Fixed section structure

```
[Title: Company Name]
[Subtitle: one-line tagline, italic]
[Meta line: HQ | Founded | Stage | Website]
1. Market Pain Points
2. Solution
3. How It Works
4. Funding
5. Founders & Key Team
6. Key Milestones to Watch
[Footer: "Prepared by [Firm] | Sources: ..."]
```

### Section guidance

**1. Market Pain Points**
- Plain bullets: structural market problems, customer pain points
- No generalities ("X is a growing market"); concrete figures or cases, or exclude
- 3-5 bullets maximum

**2. Solution**
- Opening prose of 1-2 sentences summarizing the core value proposition, company name in bold
- Labelled bullets ("**Bold Label**: explanation"): 3-5 differentiation points
- Separate items for dual revenue, customer segments, and deployment model when present

**3. How It Works**
- Labelled bullets in technical-step or operating-principle order
- Keep sequence when steps are clear: input, process, output
- Explain technical terms briefly in parentheses

**4. Funding**
- Labelled bullets per round: amount, date, key investors
- Total cumulative amount stated on the first line
- Offtake or revenue contracts as separate items, at the ledger's exact expression strength; in discussion is not signed

**5. Founders & Key Team**
- **Co-founders only by default** (CEO and CTO)
- Other team members only when directly confirmed in the transcript
- Ledger [STALE] personnel are barred, no exceptions
- Format: "**Name, Title**: prior affiliation plus one line of core career"

**6. Key Milestones to Watch**
- Labelled bullets: "**Year/quarter**: milestone"
- No relative dates; absolute years anchored on the meeting date only
- Company-stated milestones carry "(Company-stated)"

DOCX generation uses defensive code: confirm the document library, create the output directory if missing, wrap generation in error handling, and report the saved filename. Check the document-generation skill before generating.

## Analysis voice principles

Body text containing investment judgment is written as judgment the investor reached by seeing and analysing directly, never as a worker reporting to the investor or an audit report listing what was and was not confirmed.

- Conclusion first, grounds after. Each item runs fact, meaning, judgment.
- Never write absence narration in the body: "unconfirmed", "could not be confirmed", "confirmation needed", "written confirmation", "could not review", "not disclosed", "unverified". Analyse what the fact means for the investment decision and write the conclusion.
- For genuinely unknown items, state the assumption and how the conclusion changes if it is wrong, and move the item to closing conditions or post-investment tasks when needed. Each request item carries the consequence if unsatisfied.
- No internal-label boxes or shaded boxes; box content rises to the first-sentence conclusion of each section.
- Instead of a company-claim versus diligence-result comparison table, use per-metric analysis tables with interpretation included.
- No internal filenames, versions, or working-material labels in body text or footnotes. Calculated values are stated assertively, marked "our calculation" only where needed. Footnotes name the material's nature, such as management meeting or company-provided financials.
- The existing "(Company-stated)" tag and claims-ledger rules stay as they are.
- When revising an existing report to this voice, change wording only, never figures, facts, or investment terms. Count prohibited expressions before and after, and run fact comparison plus voice review at least twice.

## Step 4: Fact-gate verification (mandatory, cannot be skipped)

The self-review checklist is abolished; a context that participated in generation reviewing its own output does not block hallucination survival. Run the document-fact-gate pipeline instead.

Pass to the gate: the one-pager DOCX, the claims ledger plus transcript if present plus the ledger's source URL list, the meeting date as reference date, and one-pager mode.

The pipeline:
1. **Mechanical lint**: relative date expressions, unsourced figures, and the six sections plus footer, checked by script
2. **Fresh-context verification**: a subagent that does not know the generation history receives only the deliverable, ledger, and sources, and re-grounds claim by claim, re-checking people against current profiles, re-fetching cited URLs, and catching paraphrase drift
3. **Fail-closed merge**: contradicted claims fixed, unsupported claims deleted by default, synthesis separated, then re-lint

This is a high-stakes deliverable, so when the reliability score is under 95% the gate blocks delivery itself. At most 2 rework loops; if unresolved, stop and report. When paraphrase-drift risk is high, such as many contract or partnership claims, specify a stronger model for the verifier subagent.

## Output format spec

- **Title**: company name alone, Calibri Bold 18pt, left aligned
- **Subtitle**: one-line value proposition, Calibri Italic 11pt
- **Meta line**: Calibri 9.5pt, bold labels with regular text, for example "**HQ**: Example City, CA  |  **Founded**: 2022"
- **Section headers**: Calibri Bold 11pt, single bottom border, spacing 12pt above and 4pt below
- **Labelled bullets** (Solution, How It Works, Funding, Milestones): round bullet, "**Bold Label**: explanation"
- **Plain bullets** (Market Pain Points): round bullet, plain explanation
- **Bullet common spec**: indent left 320 hanging 320, Calibri 10pt, 2-3pt spacing between bullets
- **Footer**: single top border in light grey, Calibri Italic 8pt grey, text "Prepared by [Firm]  |  Sources: [research source list]"
- **Page**: Letter, margins 0.75 inch top and bottom, 0.875 inch left and right

Filename rule: `[Company Name], One Pager.docx`, for example `ExampleCo, One Pager.docx`.

## Final delivery format

On pass:
```
[Company Name] One Pager complete.
 QA: N claims verified, VERIFIED X, fixed Y, deleted Z, (unverified) kept W, SYNTHESIS separated V.
 Date conversions: [list] / Personnel removed: [list or "none"]
```

On failure after 2 loops:
```
Unresolved verification items: [list]
 Work stopped; instructions requested.
```

## Claim-level review

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved. Interpretation, outlook, and opinion sentences are excluded from fact review and checked for logic only.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
