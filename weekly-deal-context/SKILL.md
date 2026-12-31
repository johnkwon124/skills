---
name: weekly-deal-context
description: >
  Compact deal-context generator for a weekly workflow. Produces keyword-driven blocks of at most 40 words per deal or item, used as quick-reference briefs. Trigger when the user asks for weekly deal context, a compact or keyword version, a short deal summary, or a condensed deal brief alongside the weekly narrative. Often used in tandem with a narrative-weekly companion skill: this is the compact layer, that one is the prose layer. If the user asks for both, generate two independent markdown files.
---

# Weekly Deal Context Generator

## Purpose

Produces highly compact, keyword-driven deal blocks for fast scanning, typically used as a quick-reference brief alongside the prose narrative report. Each item is at most 40 words and reads as a structured snapshot, not a sentence-form summary.

The user's job is to capture facts. Your job is to compress them into the shortest signal-preserving form.

## Relationship to narrative-weekly

This skill produces the **compact context layer**: at most 40 words per item, keyword-driven, structured snapshots.

The companion the narrative-weekly companion skill produces the **prose narrative layer**: 60-70 words per item, flowing sentences with implication framing.

When the user asks for both ("narrative + deal context"), generate two **independent markdown files** so each can stand alone. Do not merge them.

## Coverage Context

Use saved context for current portfolio companies, pipeline targets, and business-unit partner details. Coverage scope matches the narrative companion: energy, AI infrastructure, agentic AI, climate tech.

---

## Workflow

### Phase 1: Collect Input

If the user has already pasted notes, proceed directly to Phase 2.

Otherwise, prompt:
> "Send this week's deal updates, new deals, and meeting context. Any format."

### Phase 2: Fact-Check (mandatory, silent)

For any new deal or external reference: web-search to verify funding rounds, investors, key numbers, founder info. Do not fabricate stats. If unverifiable, omit or flag.

**Do not surface the search step in the output.** Never write "based on web search," "according to PitchBook/Crunchbase," "the data shows," or any phrase that reveals the sourcing process. Facts appear in the block as if already known.

### Phase 3: Compress

Each item: at most 40 words. Format is a single block, middle-dot (.) and period separated keyword fragments, ending with the action item or open question.

Word count is checked **silently** (internal audit). Do not display word counts in the final output.

### Phase 4: Self-Review Pass (mandatory)

Before presenting the draft, run a self-review against the banned-phrasing list (see Compression Rules). The review is silent. Strip or rewrite anything that fails:

- Source attribution language ("based on web search," "per Crunchbase")
- Third-party framing ("the analysis suggests")
- Evaluation adjectives without information content ("substantial," "compelling," "strong")
- Any phrasing the principal would not write

### Phase 5: Generate Markdown

**Filename**: `Weekly_Deal_Context_MMDDYYYY.md`
**Save to**: the outputs folder, and present the file to the user

### Phase 6: Fact-Gate Verification (mandatory, cannot be skipped)

Immediately after the file in Phase 5 is saved, and before presenting it to the user, run the document-fact-gate skill. Pass: the output file path and the original source (the user's raw notes). The gate does not block on a low score for this tier, but the call itself is mandatory; if it returns a warning, surface it alongside the output rather than silently dropping it.

---

## Output Format

**Header**:
```
# Weekly Deal Context
**Week of [Month DD, YYYY]**
```

**Body**: One block per deal/item. Each block:
- Starts with **bolded company/topic name** + middle dot (.)
- Keyword fragments separated by periods or middle dots (.)
- Ends with **action item or diligence angle**
- **No word count display.**

**Target**: 4-10 items, each at most 40 words. Whole document typically 200-400 words.

---

## Compression Rules

### Block structure (implicit)
**Name**, [What/where] . [Status/numbers] . [Backers] . [Action or open question]

### Do
- Lead with the name in bold
- Use sentence fragments, drop articles ("a", "the") where possible
- Keep verified numbers (deployment count, round size, units)
- Name lead investors and notable backers
- End with a concrete next step or unresolved question
- Stay under 40 words; tighten ruthlessly

### Avoid (banned phrasing)

**Source attribution / search artifacts**, never appear in output:
- "Based on web search," "According to PitchBook/Crunchbase/[source]"
- "Public filings show," "Reports indicate"
- Any phrase that reveals retrieval

**Third-party / report tone**:
- "The analysis suggests," "It is observed that"
- "In summary," "Overall"

**AI-generated tone markers**:
- Generic adjective stacks ("innovative, scalable, market-leading")
- Marketing language lifted from company decks

**Evaluation adjectives without information content**:
- "substantial," "significant," "compelling," "promising," "strong," "interesting"
- Replace with concrete numbers or remove

**Structural**:
- Full sentences with subject-verb-object structure (use fragments instead)
- Bullet points (use middle dots (.) / periods inline)
- The fixed terminology mistranslation: write "investment thesis"

---

## Reference Examples

**New Deal (compact)**

> **ExampleCo**, university spinout. Thermophotovoltaic generator. Fuel-to-electricity via photonic crystal. Defense and drone portable power. Backed by two seed funds and an accelerator. Non-dilutive grants from three agencies. Dual-use commercial path is the angle to monitor.

**Existing Deal Update (compact)**

> **SampleGrid**, convertible note plan rejected at board. Cap table cleanup ahead of second-half equity round. Pivot to partner-led commercial collaboration on solid-state transformers for floating data centers. Target: MOU-ready by Q3, equity participation in the round.

**External Reference Call (compact)**

> **Corporate Ventures Arm**, reference call on solid-state transformers. Primary interest is voltage regulation. View: two to three years from bankable. Sidecar power supply flagged as nearer-term semiconductor-driven opportunity. Follow-up to share pipeline references.

---

