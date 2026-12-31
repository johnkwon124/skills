---
name: sourcing-summary-email
description: >
  Generates a mailbox HTML draft summarizing recently sourced companies for internal circulation. Reads meeting notes from cloud storage, synthesizes 5-bullet sections per company in English plus a second language, and creates a draft to the principal's work address. No DOCX or PDF output. Every draft passes a mandatory fact-gate verification (warn-only tier) before the draft is created, and the report states the verification score and tier threshold.

Trigger when the user lists one or more company names and asks to draft or summarize them for email, pastes company names in a sourcing context and asks for a summary or draft, adds companies to an existing draft, or asks for a single-company sourcing email.

Do not trigger for deep investment research, meeting note creation, or market maps.
---

# sourcing-summary-email

Creates a mailbox draft to the principal's work address summarizing recently sourced companies.
Output: draft only, no files saved.

---

## Workflow

### Step 1 - Parse company list

Extract all company names. Single company is valid.
Tag each as `[New]` or `[Follow up]` - infer from context, ask only if ambiguous.

### Step 2 - Find meeting notes (cloud storage)

For each company, search the meeting-notes folder.
Priority: files with "meeting note" or "meeting summary" in name. Deprioritize: "one pager", "transcript".
Prefer English version over KR.

If no file found: generate bullets from web research only - flag with "(based on public information only)" in footer.

### Step 3 - Extract content

Read the matched file.
For long documents: focus on overview, tech differentiation, funding, competitive positioning, and open questions/risks sections.

### Step 4 - Synthesize bullets

**Count:** 5 bullets. Default order below; skip and substitute if a section is absent.

#### Bullet structure

**1. Market Context & Problem** - the specific inefficiency or gap this company addresses.
Include an analytical note on why existing alternatives fall short - not just a restatement of the company's claim.

**2. Solution & Differentiation** - core technology or operational model and the concrete differentiator.
Flag unverified figures: "(company figures; not independently verified)".
Add one-line analyst read on credibility or moat depth.

**3. Business Traction** - funding round, lead investor, total raised, active pilots or paying customers.
If figures are from the company only, note it. Assess what the traction level signals about commercial validation.

**4. Competitive Positioning** - where this company sits relative to known alternatives (incumbents, other startups).
Include our preliminary view on whitespace or overlap.

**5. Key Investment Considerations** - 2-3 specific assumptions that drive the bull case, and what would need to be true.
Name the assumption, not generic risk labels. Note the recommended next diligence step.

#### Style rules (applies to both EN and KR)

- 2-3 sentences per bullet. Lead with the most important fact.
- Do NOT start with "The company-"
- Every bullet must pass the "so what" test - observation + so-what inference required.
- Numbers only if verified or clearly attributed.
- Tone: objective and analytical. Avoid promotional adjectives. Present company claims as claims; add independent read.
- **Voice check**: bullets read as the principal's own read on the company, first person implied ("Team,"
  header, no "as your AI assistant" framing), with zero drafting-process narration (how the meeting note
  was found, which file was matched, step numbers) anywhere in the HTML body. That process context stays
  in the Step 7 chat report only.

#### Second-language section rules

- Do NOT translate sentence by sentence. Re-write from the meaning.
- Analytical, concise internal-report register in the second language, with its settled sentence endings; no stiff officialese, no colloquial tone, no conjunction overuse.
- Keep technical terms in English (Series B, capex, PPA).
- Convert currency figures into the second language's natural units. Preserve caveats such as "(CEO statement, unverified)".
- Length equivalent to the English section. Do not expand.
- AI-detection target: about 20%.

### Step 5 - Build subject line

- Single company: `[New] - Company Name` or `[Follow up] - Company Name`
- Multiple companies: `[New] - Company A / [Follow up] - Company B`

### Step 6 - Create the mailbox draft

**To:** the principal's work address
**Subject:** per Step 5
**HTML body only** - do NOT pass plain `body`.

```html
<div style="font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#222;line-height:1.65;">

<p style="margin-bottom:16px;">Team,</p>

<p style="margin-bottom:20px;">
  Brief on [Company Name(s)] from a recent intro call. Second-language key lines are included under each section for quick reference.
</p>

<hr style="border:none;border-top:1px solid #ddd;margin:16px 0;"/>

<!-- Repeat per company -->
<h3 style="color:#1F4E79;font-size:14px;font-weight:bold;margin-bottom:2px;">
  [COMPANY NAME]
  <span style="font-size:11px;color:#888;font-weight:normal;">&nbsp;|&nbsp;[Sector]</span>
</h3>

<p style="font-size:11px;color:#555;margin:4px 0 8px 0;font-style:italic;">English Summary</p>
<ul style="margin:4px 0 12px 20px;padding:0;color:#333;">
  <li style="margin-bottom:6px;">[English bullet 1]</li>
  <li style="margin-bottom:6px;">[English bullet 2]</li>
  <li style="margin-bottom:6px;">[English bullet 3]</li>
  <li style="margin-bottom:6px;">[English bullet 4]</li>
  <li style="margin-bottom:6px;">[English bullet 5]</li>
</ul>

<p style="font-size:11px;color:#999;margin:12px 0 4px 0;font-style:italic;">Second-language summary</p>
<ul style="margin:4px 0 16px 20px;padding:0;color:#555;font-size:12px;">
  <li style="margin-bottom:6px;">[Second-language bullet 1]</li>
  <li style="margin-bottom:6px;">[Second-language bullet 2]</li>
  <li style="margin-bottom:6px;">[Second-language bullet 3]</li>
  <li style="margin-bottom:6px;">[Second-language bullet 4]</li>
  <li style="margin-bottom:6px;">[Second-language bullet 5]</li>
</ul>

<hr style="border:none;border-top:1px solid #eee;margin:16px 0;"/>
<!-- end company block -->

<!-- Only if meeting note was missing for a company: -->
<!-- <p style="font-size:11px;color:#aaa;">* [Company Name]: based on public information only.</p> -->

<p style="margin-top:20px;color:#444;">
  Happy to discuss further. Notes and one-pagers available upon request.
</p>

</div>
```

**Rules:**
- Replace `[Company Name(s)]` in the intro with actual company name(s) - never use placeholder text.
- No dates in the body. No signature.

### Step 6.5 - Fact-gate verification (mandatory, cannot be skipped)

Immediately after the draft body is finalized, and before creating the draft, run the document-fact-gate skill, including its mechanical lint and global writing-standard gate with first-person voice. This runs for every draft, single-company or multi-company, even without a user request; a draft created without this step is an incomplete run of this skill.

- Pass: the full draft text (subject, intro, all bullet sections in both languages) and the original sources (the meeting note files read for this draft and any URLs cited).
- This skill's verification tier is warn-only (pass 0.90). It does not block on a low score, but the call itself is mandatory; if it returns a warning, surface it alongside the output rather than silently dropping it.
- The Step 7 report must state the verification score and tier threshold in one line, for example `Fact gate 93.1% PASS (warn-only tier, pass 0.90)`.

### Step 7 - Report to user

After draft creation succeeds:

> "Draft saved: '[Subject]'. Open mailbox Drafts to review, attach meeting note file(s) if needed, and send manually."

List matched meeting note filenames. Note: cloud files cannot be attached programmatically; attachments must be added manually.


## Outreach safety addendum
Applies only when a draft or its source material lists founder/contact email addresses or proposed outreach recipients; otherwise mark N/A and change nothing. This skill still creates an internal draft only and never sends.
- Grade every contact address before it is shown as outreach-ready: verified (confirmed from a primary source), risky (pattern-matched or stale), guess (inferred, unconfirmed), invalid (bounced or malformed). Only verified addresses may be presented as ready to contact; risky/guess must be flagged, invalid removed.
- Approval gate: no outreach message is sent without the principal's explicit approval of recipient and final text. A prepared draft is not approval.
- Pre-send mechanical check (before any approved send, by the sending skill): no empty merge tags or placeholders, no banned/placeholder phrases, length within limit, all links resolve, recipient not on a do-not-contact/suppression list, address grade not invalid.
