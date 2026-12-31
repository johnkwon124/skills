---
name: "document-fact-gate"
description: "Shared QA verifier for written deliverables. Runs a document (DOCX/MD/TXT) through a four-stage pipeline: (1) mechanical lint by script, with no model involvement, covering relative-date expressions, em dashes, a fixed terminology rule, process narration, audit-voice phrasing, and unsourced figures; (2) a fresh-context verifier subagent that receives only the deliverable and the original sources, never the generation history, and re-grounds every claim; (3) a fail-closed merge where unverified claims are removed or flagged, never silently kept; (4) a global writing-standard gate covering voice, no exposed methodology or process, and an AI-detection target. Other writing skills call this at their review step, and it also runs standalone. Use when another skill calls the fact gate at review time, when asked to fact-check a document or run the review pipeline, or when given a deliverable plus sources and asked to check for hallucinations. Do not use for document generation itself or for skill code review."
---

# document-fact-gate: Shared QA Verifier

## Design principles

Hallucinations survive when the same model reviews its own work in the same context. This gate blocks that three ways.

1. **What can be mechanized, code does.** Deterministic checks cannot hallucinate and cost almost no tokens.
2. **The verifier gets a fresh context.** A subagent that has not seen the generation history receives only the deliverable and the original sources. If the verifier sees the generation context, anchoring destroys its independence. Never pass the generation conversation.
3. **Fail-closed.** A claim the verifier cannot confirm is removed or flagged by default. Unverified content never survives quietly.

Verification principle: verify by evidence, not plausibility. The verifier does not judge whether a claim sounds reasonable. It finds the claim in the sources, or reports that it could not.

The same root applies to voice (Step 3.5). A deliverable must read as if the principal researched and wrote it directly. Exposed AI process plants an unverified trust signal in the reader: "the AI checked it, so it must be right."

## Analysis voice reference

The writing principles for investment-judgment deliverables are summarized in Step 3.5, item 5. Generating skills and investment-committee reports use the same rules.

## Execution-location rule

Installed skill folders can be protected paths where every script run triggers a human approval prompt and stalls unattended execution. Therefore:

1. Before first running this skill's scripts, copy the folder once to a working copy. This copy is the only command that touches the installed path.
   `mkdir -p /tmp/fact-gate-run && cp -r "<installed folder containing this SKILL.md>/." /tmp/fact-gate-run/`
2. Run scripts as `cd /tmp/fact-gate-run && python3 -I scripts/...`. Each shell call starts fresh, so write the path out instead of relying on variables.
3. After copying, do not reference the installed path again, and do not write deliverables or temp files into the skill folder.
4. If an approval prompt still appears after copying, do not retry the same command. Report once which command was blocked and why, and wait for instructions.
5. Every `scripts/...` path in this document is relative to `/tmp/fact-gate-run`.

## Step 0: Collect inputs

```
Required:
  - Deliverable file path (.docx / .md / .txt)
  - Original sources: transcript file, reference URL list, research notes (a claims ledger takes priority when present)
Optional:
  - Reference date (for example the meeting date, as the anchor for date checks)
  - mode: generic (default) | onepager (adds structure checks)
  - voice: user-first-person (default) | anonymized-third-person. The Step 3.5-1 criterion.
    When the caller does not specify, judge from the deliverable: email, blog, and opinion
    pieces are user-first-person; externally distributed anonymized documents are
    anonymized-third-person.
```

With no original sources at all, Step 2 verification is impossible. Run only Step 1 (lint) and Step 3.5 (writing standard), and state in the QA report that claim-level verification was skipped for lack of sources and only lint and the writing standard passed.

## Step 1: Mechanical lint (script)

```bash
pip install python-docx --break-system-packages   # docx input only, first time only
python3 /tmp/fact-gate-run/scripts/lint.py "<deliverable path>" --mode <generic|onepager> --json
```

Checks (no model involvement, regex only):
- **REL_DATE (FAIL)**: relative-date expressions such as "this year" or "next summer", in English or Korean.
- **EM_DASH (FAIL)**: the long dash character. No exceptions.
- **THESIS_TERM (FAIL)**: a fixed terminology rule for one recurring mistranslation. Always correct it to the settled term; other uses of the same word are WARN.
- **PROCESS_NARRATION (WARN)**: self-referential process patterns, the deliverable narrating its own revision history. The lint only collects candidates; Step 3.5 makes the final call, because legitimate uses exist.
- **AUDIT_VOICE (WARN)**: audit-report phrasing that reports what was or was not verified instead of analysing it, such as "not disclosed" or internal-document labels. Request items in a closing-conditions appendix are legitimate, so this stays WARN and Step 3.5 judges in context.
- **UNSOURCED_FIGURE (WARN)**: a figure line with no source marker: currency amounts, percentages, comma-grouped numbers, MW/GWh. Every WARN is a candidate the Step 2 verifier must resolve.
- **MISSING_SECTION / MISSING_FOOTER (FAIL, onepager mode)**: the six sections plus footer must exist.
- Tag counts: "(Company-stated)" and "(unverified)" occurrences.

**If there is even one FAIL, do not proceed to Step 2.** Send fix instructions to the generating side and re-lint.

## Step 2: Fresh-context verifier subagent

Spawn a subagent. A mid-tier model is enough, since claim verification is easier than generation; the caller may specify a stronger model when paraphrase drift would be critical.

**Pass**: the full deliverable text, original source file paths, reference URL list, reference date, and the Step 1 WARN list.
**Never pass**: the generation conversation or reasoning history, or the generating skill's intermediate output such as outlines and drafts. No exceptions.

Verifier prompt template:

```
You are a document verifier. You did not write this document and do not know how it was written.

[Full document] ...
[Original sources] <file paths> / <URL list>
[Reference date] YYYY-MM-DD
[Lint WARN list] ...

Tasks:
1. Extract every atomic factual claim from the document.
   A factual claim is a figure, date, person's name/title/affiliation, company announcement,
   contract or partnership, or technical specification.
2. Classify each claim as one of the following. Do not judge by plausibility; find it in the sources.
   - VERIFIED: confirmed directly in a source (quote the transcript passage or the re-fetched URL result)
   - UNSUPPORTED: found in no source
   - CONTRADICTED: inconsistent with a source (quote the source and state the inconsistency)
   - SYNTHESIS: interpretation, comparison, or implication that no single source can verify
3. Re-check people's current affiliations against a current profile source. Personnel facts from
   sources more than two years old are UNSUPPORTED.
4. For claims citing a URL, actually re-fetch the URL and check the content matches.
5. Catch paraphrase drift: a source saying "in discussion" becoming "contract signed" in the
   document. Strength-shifted claims are CONTRADICTED, with the original wording quoted alongside.

Output: a per-claim classification table with grounds. VERIFIED always carries a source quote.
```

### Incremental re-verification rounds

When a later round requests incremental re-verification, add the list of changed paragraphs and the previous claim table to the inputs. The verifier re-checks claims in changed paragraphs, and sentences that reference their values, against the sources from scratch. The previous table carries over only unchanged paragraphs; it is never grounds for a changed one. The previous table is verification output, not generation history, so this does not conflict with the never-pass rule. Generation conversations, drafts, and outlines are still never passed. Mechanical lint (Step 1) re-runs on the full document every round.

## Step 2.5: Cross-model review (optional)

When the principal requests it, or for high-stakes documents, run a cross-model review with a different model from the writing model, separate from Step 2. The reviewer receives only the final document, the original sources, and the checklist. Its findings enter the Step 3 merge as additional opinion only and do not affect scoring. From round two onward, findings come back as a numbered list of items to fix: number, location, one-line reason, source location. Do not trim the reviewer's inputs.

## Step 3: Fail-closed merge

Apply the verification results to the deliverable under these rules. Make no exceptions.

```
CONTRADICTED : Must fix. Correct against the source text. If correction is impossible, delete the claim.
UNSUPPORTED  : Delete, or attach an "(unverified)" tag. The default is deletion.
               Only items the principal instructed in advance to keep stay, with the tag.
SYNTHESIS    : Separate from factual sections. Move to an Insights/Analysis block, or reposition
               so it clearly reads as analysis. Never mix with a factual claim in one sentence.
VERIFIED     : Keep.
```

After fixing, **re-run the Step 1 lint**, since fixes can introduce new violations.

## Step 3.5: Global writing-standard gate

On a deliverable that passed Step 3, check the global rules below, separately from factual accuracy. Take the Step 1 EM_DASH, THESIS_TERM, and PROCESS_NARRATION results as inputs, but judge finally here, in context. On violations, fix and re-run from the Step 1 lint, as in Step 3.

1. **Voice**: judge by the voice set in Step 0.
   - `user-first-person` (email, blog, introductions, comments, research-note body text): write in the first person as if the principal searched, checked, and judged directly. Zero expressions that expose the working agent on the surface of the deliverable.
   - `anonymized-third-person` (externally distributed or anonymized deliverables): follow the generating skill's anonymization rules, removing author names and first person throughout. The purpose is the same: erase traces that the author was an AI.
2. **No exposed methodology or process**: do not write research procedure, verification method, revision counts, or how results were derived into the deliverable body. Remove all self-narration of the form "originally written as X, changed to Y after re-checking" or "excluded because no source was found". A corrected fact is simply stated as the correct fact. Process information, when needed, goes only in the chat response to the principal (the QA report), never in the deliverable.
3. **Global style rules**: zero long dashes. Zero violations of the fixed terminology rule. No estimated or invented figures. Every figure has a source or has been deleted; cross-check that Steps 2-3 already handled this.
4. **AI-detection target**: unless the caller specifies otherwise, adjust the writing to a default target of 20% or below. Soften AI-typical patterns: over-polished openings, stock transitions repeated mechanically, and overused parallel structure. Never grade the deliverable itself in the text; that judgment is the reader's.
5. **Analysis voice**: a deliverable containing investment judgment must read as judgment the investor reached through direct analysis.
   - The conclusion is the first sentence of each section, written in fact, meaning, judgment order.
   - No sentences reporting that something is unconfirmed or could not be reviewed. Replace them with analysis of what that unknown means for the investment decision. State the assumption, what happens if it is wrong, and move the item to closing conditions or post-investment tasks.
   - No internal-label boxes, no company-claim versus diligence-result comparison tables, and no internal filenames or version labels in body text or footnotes.
   - A closing-conditions appendix is the exception, provided each request item states the consequence if it is not satisfied.
   - A voice-only revision must not change figures, facts, or investment terms. Count prohibited expressions before and after and compare.

Pass criterion: zero violations across the five items. When violations were fixed, record "Global writing standard: passed after N fixes" in the QA report. What exactly was fixed goes only in the QA report, never in the deliverable.

## Step 4: QA report

Attach a one-line summary to the final deliverable.

```
"QA: N claims verified. VERIFIED X, fixed Y, deleted Z, (unverified) kept W, SYNTHESIS separated V.
 Lint: REL_DATE fixed N, EM_DASH fixed N, THESIS_TERM fixed N.
 Global writing standard: passed / passed after N fixes (voice: user-first-person|anonymized-third-person).
 Residual risk: [number of SYNTHESIS sentences, or 'none']"
```

Provide the detailed classification table only on request.

## Caller-skill integration guide

One paragraph in the caller's SKILL.md is enough.

```
## Step N: fact-gate review
After generating the deliverable, call the document-fact-gate skill.
Pass: deliverable path, [transcript / claims ledger / source URLs], reference date,
mode=<generic|onepager>, voice=<user-first-person|anonymized-third-person>
Deliver to the principal only files that passed the fail-closed merge, the global
writing-standard gate (Step 3.5), and the QA report.
```

Do not maintain a separate review checklist in the caller. Checklist divergence is maintenance debt. Keep only that skill's own items, such as format, length, and structure, in the caller checklist, and always delegate factual verification and the global writing standard to this gate.

## Claim-level review

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved. Interpretation, outlook, and opinion sentences are excluded from fact review and checked for logic only.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
