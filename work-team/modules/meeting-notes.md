# Work Module 1: Meeting Notes

> Common principles follow `../PRINCIPLES.md`. This module defines only the inputs, verification, deliverables, and decision points specific to meeting notes.
> Execution skill: `meeting-notes` is the core. Review uses the verification gate, style polishing uses `humanizer`/`humanizer-ko`, and transcript retrieval uses a transcript-extraction skill. This module does not replace existing skill rules.

## 1. Scope and Routing

- Covers only records of meetings that have already taken place: first meetings with startups, follow-up meetings, VC/LP meetings, conference sessions, and portfolio board meeting records.
- Pre-meeting preparation is not this module. Route it to `premeeting-notes`. Even if a past transcript is attached, if the purpose is preparing for the next meeting, classify it as pre-meeting preparation.
- If there is no record at all, do not create a note. Do not write web research as if it were confirmed in the meeting. Ask the principal for one of a transcript, a recording, or detailed notes, or get a decision on converting to pre-meeting preparation.
- Review of an existing note is handled by `meeting-notes` MODE R, and the same review gate applies to the corrected version.
- Meeting-note categories are fixed in three stages (principal's rule): a **pre-meeting** is preparation before the meeting and is handled by `premeeting-notes`; a **first meeting** is the record of a first encounter with no prior meeting record (MODE A); a **follow-up meeting** is the record of a subsequent encounter where a prior meeting exists (MODE B). VC/LP, conference, and portfolio board meetings are separate types outside these three stages.

## 2. Inputs (Fixed Priority)

1. **The recording/transcript from the transcription service is the main source.** Check both the standard transcript and the bilingual live-translated transcript, fix the more complete one as the original, and leave which one was used in the internal record. First check speaker diarization, timestamps, and missing segments.
2. The principal's detailed notes, decks and materials shared during the meeting, and follow-up email.
3. Web search and public primary sources are for supplementation only. Use them only to verify facts confirmable outside the transcript, such as company identity, funding, product launches, and contract announcements.
4. Values from commercial databases are recorded with their source only in the internal Source Record. In particular, maintain the existing skill rule of not naming the database source in the body of the note.

When inputs are fixed, record internally: meeting date, attendees, and the company's official name (Entity Identity Lock); transcript type and completeness; deck version/date; scope of web supplementation; and materials that could not be accessed.

## 3. Collection Scope

- Read the transcript once to build a Transcript Ledger: claim, verbatim excerpt, location (timestamp/paragraph), speaker, and whether it is numeric. Subsequent drafting and review are based on the ledger, not on re-reading the full text, and only the surrounding original text is reopened where the ledger is insufficient.
- Always separate in the transcript: (a) what was actually said, (b) what was decided, (c) action items with owners and deadlines, and (d) analyst inference. Do not mix inference into factual sentences.
- Web supplementation is limited to verifying transcript claims and understanding background. Collection items: official company name, founding, and headquarters; the most recent round (amount/valuation, and announced vs. closed); product, customer, and partnership announcements; and regulatory/certification status. Search for counter-evidence (delays, cancellations, litigation, reports of customer churn) with the same intensity.
- Collaboration, synergy, or introduction touchpoints with the firm are not included in the English or Korean DOCX (existing skill rule). Only when the principal separately instructs it are they separated into an internal-only memo.

## 4. Numeric Verification

- Numbers that come out of a meeting are by default **company claims**. Do not promote them to established facts before independent confirmation.
- Fix metric definitions first: cumulative vs. single round, announced amount vs. closed amount, equity vs. grant, revenue vs. backlog, total contract value vs. annually recognized amount, the denominator of utilization rates, and MW/GWh units. If definitions differ, do not treat it as a conflict; resolve it in the note.
- If there are multiple candidate values for the same metric, choose one canonical value and use it. Do not make the reader choose. However, if the difference between the company's statement and the verified value changes the investment judgment or follow-up questions, record it once in Claimed vs. Verified and in Key Questions.
- Derived figures (growth rates, unit economics, market share, runway in months) are recalculated with a script/calculator, and the input values and formulas are left in the internal ledger. If recalculation is not possible, mark it as partially verified.
- Do not convert undisclosed values to 0 or "none." For unverified values, attach only their character (e.g., company-reported).

## 5. Claim Ledger Fields (Meeting-Note-Specific)

Add the following to the common ledger fields.

| Field | Content |
|---|---|
| Source type | Transcript / deck / principal's memo / web primary source / database / company claim |
| Original location | Timestamp or deck page, web URL and access date |
| Statement strength | Confirmed / planned / target / under discussion / estimate. If the note sentence becomes stronger than the original, mark it as drift |
| Canonical status | Adopted value, rejected candidates and reasons for rejection (e.g., definition differences) |
| Judgment impact | If this claim is wrong, does the investment judgment or follow-up questions change? |
| Follow-up verification | Whom to verify with, what, and by when |

If a core claim (funding, revenue/customers, technical performance, schedule, action items) is unresolved, do not recommend Level 2 (team-shareable). It may be delivered as a Level 1 internal draft with flags attached.

## 6. Deliverables

- One English note DOCX and one Korean note DOCX. Create only these two files. Create PDF or markdown files only when the principal explicitly asks.
- Provide 5-8 Key Questions in Korean, inline in chat only.
- English approximately 600-900 words; Korean at 60-70% of the original length. A reader who does not know the company must be able to understand the technology, revenue model, problem, competitive position, and commercial progress.
- Do not use the author's real name or first person. Replace with neutral expressions such as "the firm." Do not leave internal mode labels, agent names, or internal markers such as `[UNVERIFIED]` in the final DOCX.
- Remove AI tells with humanizer/humanizer-ko, but do not change numbers, proper nouns, or statement strength. After polishing, redo the numeric cross-check.
- After saving, re-extract the DOCX text and confirm that the reported content matches the actual file before saying it is complete.

## 7. Review Checks (Fixed Order)

1. Entity Identity Lock: fix the official names of the company, people, and fund from authoritative sources.
2. Mechanical lint: internal markers, relative dates, prohibited expressions, and a list of numeric sentences.
3. Fact-check by a verifier who is not the producer: transcript-ledger cross-check, web cross-confirmation, statement-strength drift, and canonical-value consistency.
4. Four objective reviews: suitability (does it answer the meeting's purpose), appropriateness (scope, sensitive information, exclusion of firm-related content), reliability (source grade and recency), and truthfulness (consistency with the meaning of the original).
5. Independent verification by the verification gate: apply Tier 2, pass 0.95, the tier for `meeting-notes`, as-is. If it falls short, block delivery and rework up to 2 times. If it still falls short, stop and report to the principal.
6. In the delivery report, include the verification-gate score, the tier standard, and the total number of claims / verified / partially verified / unresolved counts.

Note: The verification-gate score and the Tier 2 block are a **note-delivery quality gate**. They are not the final judgment on the investment decision or on team sharing. The sharing-level (Level 1/2/3) recommendation is presented separately based on the ledger and integrity checks, and the final decision is the principal's.

## 8. Internal-Only Layer vs. Team-Share Layer

- **Internal-only (principal only)**: Source Record, Transcript Ledger, claim ledger, severity judgments in Claimed vs. Verified, red-flag severity, negotiation/follow-up strategy, firm-touchpoint memos, and details of verification-gate findings.
- **Team-share layer**: The cleaned-up English and Korean DOCX and Key Questions. Do not carry internal severity, suspicion, or judgment framing over as-is. For unresolved items, only when they change a judgment or a question, write in one sentence what is not known and why it matters.
- When writing rebuttals or concerns, attach severity: whether it is a major red flag or a manageable flag, how the conclusion changes, and what would verify or mitigate it. Keep severity in the internal layer only.

## 9. Principal Decision Points

- When there is no record: stop the note vs. convert to pre-meeting preparation.
- When Tier 2 is still not met after 2 rounds of rework at the verification gate: whether to deliver as an exception. Without an explicit instruction, do not deliver.
- Level 2 team sharing and Level 3 external sending approval. Fix and present the recipients and scope first.
- When a conflict between a company statement and a verified value affects judgment: whether to send it as a follow-up question or verify directly with the company.
- Approval of follow-up emails or introductions among the action items that need to be sent in the principal's name. Separate drafting from sending.
