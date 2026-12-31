---
name: 13f-guru-tracker
description: "Two tracks in one skill. (1) Quarterly 13F guru-tracking workflow: verified CIK roster, dormant and renamed-entity checks, quarter-over-quarter holdings comparison, producing a bilingual English plus second-language report. (2) Weekly Congressional trading check: verified roster, official-filing cross-verification, and a gap-check against the principal's actual holdings, producing a second-language, table-formatted report with no long prose paragraphs. Every report passes mandatory independent document-fact-gate verification before delivery (warn-only tier, pass 0.90), with the score and tier stated in the delivery report."
---

# 13F Guru Tracker

## Trigger
The user asks for a quarterly (or ad hoc) update or comparison of 13F institutional
holdings for the tracked "guru" roster, asks to add or remove a manager from that
roster, or asks for the weekly Congressional trading check (separate section below).

## Fixed roster (re-verify CIKs at least annually)
Bucket 1 (concentrated bets, primary copy-strategy signal):
- Warren Buffett / Berkshire Hathaway Inc, CIK 1067983
- Stanley Druckenmiller / Duquesne Family Office LLC, CIK 1536411
- David Tepper / Appaloosa LP, CIK 1656456 (not the dormant CIK 1006438)
- Bill Ackman / Pershing Square Inc, CIK 2026053 (not the old Pershing Square Capital
  Management CIK 1336528, which now files 13F-NT only)
- Seth Klarman / Baupost Group LLC/MA, CIK 1061768
- David Einhorn / Greenlight Capital, CIK 1489933 (the real filer is DME Capital
  Management, LP, not Greenlight Capital Inc CIK 1079114, which stopped filing)
- Daniel Loeb / Third Point LLC, CIK 1040273
- Carl Icahn / Icahn Enterprises, CIK 921669 (individual filer "Icahn Carl C"; the
  Icahn Enterprises and Icahn Capital entities file 13F-NT only)
- Christopher Hohn / TCI Fund Management Ltd, CIK 1647251
- Chase Coleman / Tiger Global Management LLC, CIK 1167483
- Philippe Laffont / Coatue Management LLC, CIK 1135730
- Andreas Halvorsen / Viking Global Investors LP, CIK 1103804
- Cathie Wood / ARK Investment Management LLC, CIK 1697748

Bucket 2 (multi-strategy and quant, observation only; do not treat individual
positions as high-conviction signal):
- Citadel Advisors LLC, CIK 1423053 (not dormant affiliate Citadel Advisors II,
  CIK 1576996)
- Point72 Asset Management, L.P., CIK 1603466
- D. E. Shaw and Co., Inc., CIK 1009207 (not the LP entity, CIK 1009268, which files
  13F-NT only)
- Millennium Management LLC, CIK 1273087
- Renaissance Technologies LLC, CIK 1037389
- Jane Street Group, LLC, CIK 1595888 (parent; not Jane Street Capital, LLC
  CIK 1450698, which files 13F-NT only)

Bucket 3 (macro and index-like, reference only, low individual-stock signal):
- Ray Dalio / Bridgewater Associates, LP, CIK 1350694
- Jeremy Grantham / GMO LLC, CIK 1352662

Excluded: Michael Burry / Scion Asset Management. Deregistered from the SEC and no
longer files 13F; do not track it as an active filer.

## Steps (quarterly 13F track)
1. For each roster CIK, fetch the SEC submissions record for that CIK (zero-padded to
   10 digits) from the SEC EDGAR data service and confirm the most recent 13F-HR (not
   13F-NT) filing date and accession number.
2. Fetch the information-table XML for the current and prior comparison quarter from
   the EDGAR archives path for that CIK and accession number (dashes removed).
   Namespace-prefixed tags need stripping before parsing.
3. Normalize value units: most filers report actual USD in the value field, but confirm
   per filer against the filing cover page table-value total; some filers have
   historically reported in thousands.
4. Diff current versus prior quarter per manager: new positions, full exits, and
   share-count changes of 10% or more on existing positions, ranked by dollar value.
5. Before finalizing, cross-check any surprising finding (a stale filer, an entity that
   stopped filing, a merger or rename) against a live web search. Do not rely on EDGAR
   name-matching alone, because manager names and legal filing entities frequently
   diverge (the known cases are listed in the roster above; more may emerge as new
   entities are formed).
6. Write the comparison as a bilingual summary (plain English plus the principal's
   second language, kept easy to read). If a formal deliverable is requested, build a
   DOCX plus matching PDF in the established house style (navy, gold, and light color
   scheme; clean heading, paragraph, note, and table styles; table column widths that
   sum within the page width), or fold findings into the existing pipeline plan
   document.
7. Never fabricate a CIK, filing date, or position value. If a filing cannot be
   confirmed, mark it "not found" rather than estimating. Flag any manager whose CIK
   mapping seems to have changed since this list was last verified.

## Weekly Congressional Trading Check (separate track)

This track is fully independent of the 13F institutional track above. Roster, sources,
and verification method all differ; never mix the two.

### Roster
Active (check every week for new disclosures):
- Nancy Pelosi, House Representative, California
- Dan Crenshaw, House Representative, Texas
- Tommy Tuberville, U.S. Senator, Alabama
- Ro Khanna, House Representative, California

History only (not checked for new trades):
- Marjorie Taylor Greene, former House Representative, Georgia. After leaving office a
  former member is no longer subject to STOCK Act disclosure, so exclude from the
  weekly check and consult only when past trading history is needed.

Members who have announced retirement, lost a primary, or are running for another
office remain sitting members, with full STOCK Act disclosure duties, until their term
actually ends. Keep tracking them as active until they truly leave office. At the start
of each weekly check, re-confirm each active member's status (resignation, expulsion,
death, or term end moves a member to history-only from that point) and check the status
of any pending legislation that would ban Congressional stock trading; if such a ban
takes effect, the track's character changes from new-trade monitoring to violation
monitoring and this skill must be updated at once.

### Methodology
1. Scope: only the four active members. The baseline for "since the last check" is the
   most recent disclosure date actually verified and reported in the previous run. On a
   first run with no prior record, use a 45-day window (matching the disclosure
   deadline) and state that explicitly in the report.
2. Sourcing and cross-verification: pull first-pass candidates from a structured
   aggregator (for example Quiver Quantitative), then adopt only trades confirmed
   against the official filing: Periodic Transaction Reports (PTRs) in the Clerk of the
   House financial-disclosure portal for House members, and the Senate electronic
   filing system (eFD) for Senators. A trade that appears only on an aggregator and
   cannot be confirmed in the official filing is treated as unconfirmed and is not
   reported. Never invent a trade.
3. The STOCK Act disclosure deadline is 45 days after the trade, so disclosure date and
   trade date differ; record both. Watch name-spelling variants between aggregator and
   official filing; confirm identity by district or state, not by birth date.
4. Distinguish "no new disclosure" from "check failed" explicitly. If the official
   source was queried normally and shows nothing new, say so. If the official site is
   unreachable or conflicts with the aggregator so no judgment is possible, mark "check
   failed"; never present it as "no new disclosure", and never reuse last week's data
   as if it were this week's result.
5. For each new trade record: person, security and ticker, buy or sell, trade date,
   disclosure date, amount range exactly as disclosed (never convert a range into an
   estimated exact amount), and the official filing link. Run the gap-check only for
   buys.
6. If all four members are confirmed as "no new disclosure this week", report that fact
   briefly and explicitly, so silence is never mistaken for broken automation.

### Report format
Write in the principal's second language only, table-formatted, with no English section
and no long prose paragraphs. Short one-to-two-sentence notes may sit directly under a
table only where a table cannot carry the content (reason for an unconfirmed item,
background on a status change). Never phrase anything as a buy or sell recommendation;
report facts only (who traded what, when, and in what amount range).

Tables, in this order; Table 1 is mandatory every week, the rest appear only when they
have content:
- Table 1, per-person status (all four active members): person, status (no new
  disclosure / N new trades found / check failed), most recent verified filing date,
  one-line note (source, or a low-confidence flag when the Senate source could not be
  reached directly).
- Table 2, new-trade detail (only if at least one new trade): person, security and
  ticker, buy or sell, trade date, disclosure date, amount range, official filing link.
- Table 3, unconfirmed or carried-over items (only if any): item, aggregator source,
  weeks carried over, reason unconfirmed.
- Table 4, gap-check results (only if a new buy triggered the gap-check): newly bought
  security, whether the principal already holds it, sector, counterargument.
- Table 5, political status and legislation trends (when something changed or a
  periodic re-check is due): category, content, date.

### Gap-check against the principal's holdings
Run only when at least one new buy is found (skip when only sells or no disclosures).
1. Read the principal's current holdings roster fresh at that moment from wherever the
   portfolio-tracking workflow maintains it. Do not copy or cache holdings inside this
   skill; always read the source so the check reflects the latest state. Check only
   whether the ticker exists anywhere in the principal's portfolio; do not aggregate
   quantities across accounts.
2. If the holdings roster is unavailable in the session, skip the whole gap-check and
   state that in the report. Do not fill the gap by guessing.
3. If the newly bought ticker is not held, flag it with: security name and ticker, a
   one-line sector description, and at least one counterargument relevant to a buy
   decision (for example low liquidity making the disclosed timing a poor guide to
   execution price, committee jurisdiction overlapping the sector, or a late signal
   after a large run-up). Use only arguments that actually apply; do not repeat a
   mechanical formula each week.
4. Never phrase the gap-check as a buy recommendation. Present the fact, sector
   context, and counterargument; the judgment is the principal's.
5. If the principal already holds the security, create no gap flag; add one reference
   line noting the principal already holds it.

## Independent verification (mandatory, cannot be skipped)

Immediately after a report (quarterly 13F or weekly Congressional) is saved, and before
presenting it to the user, run the document-fact-gate verification pipeline. This runs
even without a user request; a delivery without this step is an incomplete run.

- Pass: the report file path (or full text), the original sources (official filing URLs
  and aggregator URLs used), and the calling skill name (13f-guru-tracker, for tier
  detection).
- This skill's verification tier is Tier 1 (pass 0.90). The tier written here overrides
  verifier-side defaults. Tier 1 does not block delivery, but the call itself is
  mandatory; surface any warning alongside the output rather than silently dropping it.
- The delivery report must state the verification score and tier threshold in one line,
  for example: "Verification 93.1% PASS (Tier 1, pass 0.90)".

## Verification checks
- Confirm zero formula errors if any spreadsheet output is produced.
- Confirm no em dash character appears anywhere in the output.
- Spot-check at least two reported position changes against a third-party aggregator
  (for example WhaleWisdom, 13f.info, or HoldingsChannel) before delivering the 13F
  track, or against a second Congressional-trading aggregator (for example Capitol
  Trades) before delivering the Congressional track.
- Congressional track only: confirm every reported trade traces back to an official
  House Clerk or Senate eFD filing, not just the aggregator.
