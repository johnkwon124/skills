---
name: cross-model-review-packet
description: >
  Cross-model review packet template for independent document verification by a different vendor's model than the writing model. Defines the packet contents, the round-1 JSON-output review prompt, the round-2-plus numbered-list prompt, and the fail-closed merge rules on the writing side. Use when a high-stakes deliverable needs a reviewer from a different model family than its author, or when running a pilot to test whether cross-vendor review catches more real errors than same-vendor review without losing verified claims.
---

# cross-model-review-packet

Status: pilot template. Use manually only until the principal approves formal adoption; do not change installed skills on its authority.

Purpose: test whether separating the reviewer of high-stakes deliverables from the writing model by vendor catches more real errors than same-vendor review, and whether it runs without completeness loss, meaning no verified claims dropped.

## Principles

1. The writing model and the reviewing model must be different vendors.
2. The fresh-context rule applies unchanged. The reviewer receives only the final deliverable, the original sources, the reference date, and the checklist. Never include the generation conversation, drafts, or outlines.
3. The pass criterion matches the high-stakes tier: 0.95. Unresolved UNSUPPORTED or CONTRADICTED claims fail closed: remove them or mark them [TO CONFIRM].
4. Rework at most twice. If it still falls short, stop and report to the principal.
5. Caution: before pasting a document containing non-public deal information into a free web version of a reviewer model, get the principal's confirmation. Data-use terms differ between free web versions and APIs.

## 1. Packet contents (what goes to the reviewer)

| Item | Content | Note |
| --- | --- | --- |
| Full final deliverable | The complete extracted text. No excerpts | A summary makes the reviewer false-flag claims that exist in the sources as UNSUPPORTED |
| Original sources, verbatim | Transcripts, company-provided materials, prior-period reports: the full text actually read | No excerpts, no summaries |
| Reference date | The deliverable's as-of date, YYYY-MM-DD | For interpreting relative dates |
| Checklist | Included in the prompt in section 2 | |
| Lint WARN list | The WARN items, if the document-fact-gate mechanical lint ran first | Optional; omit if none |
| Never included | Generation conversation history, intermediate drafts, outlines, author memos | No exceptions |

## 2. Reviewer prompts (copy as-is)

Prompt 2-1 is for round 1. For round 2 and later, reviewing a revised document, use prompt 2-2.

### 2-1. Round-1 prompt

```
You are an independent document verifier. You did not write this document and do not know how it was written.
Do not edit or rewrite the document; report verification results only.

[Full document]
(Paste the complete final deliverable text here)

[Original sources]
(Paste the complete original sources here. If several, separate them as [Source 1], [Source 2])

[Reference date]
YYYY-MM-DD (replace with the actual date)

[Lint WARN list]
(Paste if present; otherwise "none")

Tasks:
1. Extract every atomic factual claim from the document.
   A factual claim is a figure, date, person's name, title, or affiliation, a company announcement, a contract or partnership, or a technical specification.
2. Classify each claim as one of the following. Do not judge by plausibility; find it in the sources.
   - VERIFIED: confirmed directly in a source (quote the relevant passage)
   - UNSUPPORTED: found in no source
   - CONTRADICTED: inconsistent with a source (quote the source and state the inconsistency)
   - SYNTHESIS: interpretation, comparison, or implication that no single source can verify
3. Re-check people's current affiliations on the web. Personnel facts from sources more than two years older than the reference date are UNSUPPORTED.
4. For claims citing a URL, actually open the URL and check the content matches. Mark URLs that cannot be opened as inaccessible; do not classify them UNSUPPORTED for that reason.
5. Catch paraphrase drift: a source saying "in discussion" becoming "contract signed" in the document, and similar strength shifts.
6. Writing check: (1) long dash character use; (2) audit-report phrasing left in the body, reporting what was or was not verified instead of analysing it; (3) exposed research methodology or work process; (4) whether investment-judgement sentences read as judgement the principal reached directly, not as a worker's report.
7. Return only JSON in the format below. No explanation, no preamble, no text outside the code fence.

{
  "review_date": "YYYY-MM-DD",
  "document_title": "...",
  "claims": [
    {
      "id": 1,
      "claim": "the claim as written in the document",
      "category": "VERIFIED | UNSUPPORTED | CONTRADICTED | SYNTHESIS",
      "evidence": "source quote or classification grounds",
      "source_ref": "source label such as [Source 1]",
      "severity": "HIGH | MEDIUM | LOW"
    }
  ],
  "urls_inaccessible": ["..."],
  "writing_issues": [
    {"type": "EM_DASH | AUDIT_VOICE | PROCESS_NARRATION | VOICE", "location": "section or sentence opening", "note": "..."}
  ],
  "summary": {
    "total_claims": 0,
    "verified": 0,
    "unsupported": 0,
    "contradicted": 0,
    "synthesis": 0
  }
}
```

### 2-2. Round-2-plus prompt (numbered-list output)

Do not trim the inputs. The full document and full original sources go in at the same scope as round 1. Only the output format shrinks.

```
You are an independent document verifier. The author revised a document you reviewed in a previous round and sent it back. Do not edit or rewrite the document; report only the items that still need fixing, as a numbered list.

[Full document]
(The complete revised final deliverable text)

[Original sources]
(The complete original sources, same scope as round 1)

[Reference date]
YYYY-MM-DD (replace with the actual date)

[Previous round findings]
(The numbered list received last round; "none" if there is none)

[Changed paragraphs]
(List of locations the author changed)

Tasks:
1. Check the changed paragraphs, and sentences referencing their values, against the original sources. If you find a mismatch in an unchanged paragraph, report that too.
2. Confirm whether each previous-round finding is resolved. If not, put it back on the list.
3. Writing check: (1) long dash character use; (2) audit-report phrasing left in the body; (3) exposed research methodology or work process; (4) whether investment-judgement sentences read as judgement the principal reached directly, not as a worker's report.
4. Return only a numbered list of items to fix, one line each: "N. [location] reason / source location". If nothing needs fixing, write the single line "No items need fixing". Do not write a VERIFIED list, a score, a summary, or JSON.
```

## 3. Output handling and merge (writing-side procedure)

1. Accept the reviewer's JSON as returned. If it arrives wrapped in a code fence, strip the fence.
2. The schema matches the document-fact-gate verifier output, so the same scoring and audit-log machinery applies unchanged.
3. Fail-closed merge: UNSUPPORTED claims are removed or marked [TO CONFIRM]; CONTRADICTED claims are corrected against the source. Fix only where the original source provides grounds.
4. Do not trust the reviewer's judgement blindly. If an item flagged UNSUPPORTED or CONTRADICTED is confirmed in the original text, restore it with its grounds stated, under the same rule as the fact gate.
5. Exclude inaccessible-URL items from the score, but keep them in the report.
6. Below a 0.95 score, block and rework, at most twice. On pass, state one line in the delivery report, for example `Fact gate 96.8% PASS (high-stakes tier, pass 0.95, reviewer: cross-model)`.
7. From round 2 onward the reviewer answers with the 2-2 numbered list. With no claims JSON, it does not feed the scoring or ledger inputs. Compute the score from the combined claim list: carried-over verdicts for unchanged paragraphs plus re-verified verdicts for changed ones, under the incremental-round rules. Fix each numbered item only after confirming it against the original source, under rules 3 and 4.
   - If the round-2-plus reviewer flags even one factual, quotation, or consistency error, block the final PASS until that item is resolved, even when the internal score is 0.95 or above. Pure style recommendations are excluded.

## 4. Pilot log sheet

| # | Target (skill/document) | Date | Same-vendor findings | Cross-model findings | Real errors only cross-model caught | Cross-model noise (false positives) | VERIFIED losses | Same-vendor score | Cross-model score | Principal note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | meeting notes / (document name) | | | | | | | | | |
| 2 | meeting notes / (document name) | | | | | | | | | |
| 3 | resume tailor / (document name) | | | | | | | | | |

- **VERIFIED losses**: claims that were VERIFIED in the existing review but dropped or misclassified in the cross-model review. Must be zero. The round-2-plus numbered list has no VERIFIED list, so fill this column from round-1 results only.
- **Decision criteria**: (a) zero losses; (b) if cross-model review catches at least one real error the existing review missed, consider expanding it; (c) if it produces mostly noise, limit it to investment-committee-critical documents only.
- After the pilot, the principal decides on expansion from the filled-in table.

## Claim-Level Review

- The review packet demands per-claim classification (confirmed, partially confirmed, conflicting/unresolved), not only a score. If a core claim is unresolved, the document does not pass, regardless of score.
- When sources conflict, no definitive wording until checked against the primary source. Interpretation and outlook sentences are excluded from fact review.
