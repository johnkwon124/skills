---
name: conference-recap
description: >
  Writes conference recap notes for a venture investor, following a structure, first-person observation tone, and argument pattern reverse-engineered from real recap documents. Ends with a verification checklist, and the finished recap always passes an independent document-fact-gate verification before delivery (Tier 1 warn-only, pass 0.90, warns without blocking), with the score and tier stated in the delivery report. Use when making a recap, trip report, or attendance note after a conference, summit, or forum, when turning session transcripts or meeting memos into an investment-angle recap, or when setting the outline of a recap draft first. Not for daily news digests, deal one-pagers, or plain meeting notes.
---

# conference-recap

Where a conference-report skill owns the document-generation pipeline, this skill defines the structure, voice, and argument standards, reverse-engineered from the principal's actual recap documents. The two can be used together.

## 1. Language rules

- Default to the language of the most recent recap of the same kind. Some events are produced as a bilingual pair, others in English only. If unclear, confirm once with the principal whether it is English body plus a second-language summary.
- Keep company names, technical terms (800V DC, CPO, RDHX), and numeric units in their original form.

## 2. Document structure template

Header: conference name, subtitle (Conference Participation and Sector Intelligence Report), place and dates, author.

**Part I. Sector Theme Diagnosis (executive summary, about 1.5-2 pages)**
- First paragraph opens with a one-sentence claim about where the event's centre of gravity moved from and to, for example "from training to inference, from the chip to the infrastructure around the chip".
- Three to six themes. Each theme runs: one-line claim, then evidence seen at the event (presentations, exhibit composition, panel consensus), then investment implication.
- Last paragraph: which layers the startups and exhibits split into, and where defensibility sits.
- Name cross-session connections at this point, for example three sessions addressing the same question.

**Part II. Session Deep Dive (attended sessions, about 1-1.5 pages each)**
Three blocks per session:
1. Session header: title, speaker name, title, affiliation.
2. Recap: narrate in logical flow, speaker's claim, then figures and cases presented, then Q&A. Not a list; retracing what was heard in the room.
3. Analytical Insight: strengths and weaknesses of the claim, gap against market reality, investment-angle points, connection to the sector themes. When a figure is the speaker's own claim, say so.

**Part III. Key Companies and Meetings**
- Companies met directly: Company Profile, Core Technology, Strategic Assessment. Funding down to round, amount, and lead investor.
- Companies seen only at a booth: same three fields, marked "booth and public materials only, no meeting".
- Group by category, for example Interconnect, Thermal, Power Delivery.
- No priority-ranking column unless requested; dissolve ranking into the conclusion prose.

**Part IV. Conclusion and Strategic Roadmap (about 1 page)**
- First paragraph: the overall conclusion in one sentence, for example "the competitive frontier of AI has moved to the physical layer".
- Second paragraph: investment allocation, where to focus sourcing, with one or two representative companies and grounds.
- Last: about three concrete follow-up actions: with whom, what to verify, which milestone. Do not repeat Part II sentences.

Length: sessions x 1.2 pages, plus Part I 2 pages, plus meetings x 0.5 pages, plus Part IV 1 page, roughly. Parts I and IV are mandatory; omit the rest when not applicable.

## 3. Argument patterns

1. Claim first: every section and paragraph opens with the conclusion sentence; evidence follows.
2. Mix three kinds of evidence: speaker statements, quantitative figures, and composition ratios observed on the exhibit floor or panels.
3. Attach a source character to every figure: company announcement, independent reporting, or own estimate. Unverified figures are written as such.
4. Put counterarguments and limits in the same paragraph: "however", "this holds only for".
5. Rise from individual cases to sector structure: every company assessment connects to one Part I theme.
6. Investment implications take the form "which layer is defensible": a saturated software layer versus a physical-layer moat, or pick-and-shovel over developers.
7. Follow-up actions in the conclusion are written in verifiable units: data to request, milestones to track.
8. Include what was heard directly, figures, and disagreements. Exclude slide marketing copy, plain product-spec listings, and transcription noise.

## 4. Voice rules

- First-person observation tone: "I attended", "in my judgement", "what I took away". No third-person summary voice.
- Objective grounds in a personal voice. No biased adjectives such as innovative or groundbreaking.
- Mix sentence lengths, no padding, plain words. No long dash character; substitute colons, commas, parentheses.
- Minimise bullets in the Recap; narrative paragraphs are the centre. Tables only for exhibit scans or comparisons.
- Banned words: transcript, "the speaker said", "this report", groundbreaking, revolutionary.

## 5. Verification checklist

1. Mechanical checks: banned-word grep, zero long dashes, zero placeholders such as TBD or bracketed gaps.
2. Claim-level classification: classify the body's atomic claims as VERIFIED, UNSUPPORTED, CONTRADICTED, or SYNTHESIS. SYNTHESIS must read as the author's judgement in the sentence itself.
3. High-materiality items (funding amounts, valuations, dates, contract terms, power, voltage, and yield figures, job titles) get re-checked one-to-one against the original transcript or public materials.
4. Confidence score = VERIFIED / (VERIFIED + UNSUPPORTED + CONTRADICTED), with high-materiality claims weighted double. Target 95% or above. Never launder the score by fixing first; compute it on the draft as written.
5. No unsourced URLs or statistics. A link absent from the source list is a failure.
6. Suspect transcription errors in names, titles, and affiliations, and re-confirm them.
7. When a company's figures differ from a past recap, state the newest grounds or downgrade to UNSUPPORTED.
8. Leave the verdict, score and fix list, as a QA memo at the document's end, never in the body.

## 6. Fact-gate verification (mandatory, cannot be skipped)

The section 5 self-checklist runs in the same context that wrote the draft, so it cannot fully prevent hallucination survival. Immediately before delivering the finished recap, run the document-fact-gate skill automatically, whether or not the principal asked for a review. Delivery without this step is an incomplete run of this skill.

- Pass: the full recap text or file path, the original sources (session transcripts, meeting memos, cited URL list), the reference date (conference date), and the entity name (conference name).
- This skill's verification tier is Tier 1 warn-only, pass 0.90. A tier stated in this skill takes precedence over the verifier's default. It does not block on a low score, but the call itself is mandatory; if it returns a warning, deliver it alongside the recap as-is.
- The delivery report must state the verification score and tier in one line, for example `Fact gate 93.1% PASS (Tier 1 warn-only, pass 0.90)`.

## 7. Work sequence

1. Identify inputs: conference metadata, per-session transcripts, meeting memos, themes that must be included.
2. Classify file types and read only what is needed.
3. Show the structure outline to the principal and get approval. Write no body text before approval.
4. Write Part I last, after reading all sessions and extracting themes; it sits first in the document.
5. After writing the body, verify with the section 5 checklist, fix, and re-check.
6. Web search only to confirm uncertain figures, at most twice per session.
7. Immediately before delivery, run section 6 verification and state the score and tier in the delivery report.

## Claim-Level Review

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved. Interpretation, outlook, and opinion sentences are excluded from fact review and checked for logic only.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
