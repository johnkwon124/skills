# Work Module 3: Portfolio

> Common principles follow `../PRINCIPLES.md`. This module defines only the inputs, verification, deliverables, and decision points specific to portfolio company management.
> Connected skills: operations, tracking, and briefings are `deal-ops` (Korean, Tier 1), board meeting records follow the `meeting-notes` module, and review is the verification gate. This module does not replace existing skill rules.

## 1. Scope

- Covers board-material analysis and board meeting notes for portfolio companies, sales-status tracking, current ownership percentage, investor rights, returns by exit scenario, and checks on follow-on investment, bridge, and M&A situations.
- New-deal sourcing/screening and formal diligence are not this module. Route them to the sourcing skills and the due-diligence module respectively. However, if a follow-on investment review deepens to diligence level, apply the due-diligence module's financial and data-room procedures together.
- Fix the as-of point per company: last contact date, last board-material date, and last financial-material date. Do not write stale materials as if they were the current state.

## 2. Inputs

1. Board materials (deck, financial package, KPI dashboard) and board meeting transcripts and memos. If a recording from the transcription service exists, follow the meeting-notes module procedure.
2. Investment documents: term sheet, SPA, shareholders' agreement, articles of incorporation, cap table, and follow-on round documents. Confirm ownership percentage and rights only from these originals.
3. Company update emails, management reports, and the principal's contact records.
4. Tracker: internal records such as the Portfolio Care tab of the internal deal and portfolio tracker. Do not use tracker values as confirmed values before cross-checking against the originals.
5. Public materials: follow-on round announcements, customer and partnership announcements, hiring and organizational changes, and counter-signals (layoffs, litigation, management departures).

When inputs are fixed, record: material dates and versions, the as-of month of financial materials, the cap-table as-of date, materials that could not be accessed, and the gap period since last contact.

## 3. Collection Scope (Fixed Items per Company)

- **Sales status**: Revenue (recognition basis), orders and pipeline amounts by stage, major customers and concentration, contract renewals and terminations, and price and margin changes. Classify by contract status (paid / pilot / LOI / under discussion), not logo count.
- **Financials and runway**: Cash, monthly burn, debt and leases, committed spending, financing plans distinguished as confirmed / under discussion / hoped for, and the runway limit point.
- **Organization and product**: Key personnel changes, product launches and delays, certification and regulatory milestones, and technical validation status.
- **Capital structure**: Most recent round terms, valuation, major shareholder changes, and the status of bridge, down-round, and M&A discussions and the scope of party disclosure.
- **Counter-evidence**: Items short of plan, repeated schedule delays, customer churn, key personnel departures, and signs of cash strain. Collect with the same intensity as the positive items in company reports.

Core figures (cash, runway, financing size, M&A floor) that appear in only a single source (e.g., one internal brief) are not used as confirmed values. Attach the source and as-of date, and separate them as items requiring direct company confirmation.

## 4. Ownership Percentage and Investor Rights Verification

- Calculate ownership percentage from the cap-table original: shares held, fully diluted share count, whether the option pool is reflected, and conversion assumptions for convertible securities (SAFEs/convertible notes). Do not use an ownership percentage that does not state its denominator definition.
- Recalculate dilution before and after the round. Present the amount needed to maintain ownership percentage when participating in a follow-on investment (pro-rata), together with the formula.
- Confirm investor rights from the original clauses of the investment documents: board seat/observer, information rights, pro-rata rights, liquidation preference (multiple and participation), anti-dilution provisions, protective provisions (consent rights), registration rights, and rights of first refusal and co-sale. Do not confirm from summaries or memory.
- Separate rights-exercise deadlines, notice obligations, and information-provision cycles into calendar items. Notify the principal of time-limited rights before they expire.
- If documents cannot be accessed, mark "unverified" and write which document must be seen to close it. Do not write as if a right exists by assumption.

## 5. Exit Scenario Returns

- Set at least 3 scenarios: downside (asset sale, down round, liquidation), base (M&A or follow-on round valuation), and upside (large exit). State each scenario's exit enterprise value, timing, and whether probability weighting is applied.
- Recalculate returns with a script/calculator: invested principal (by round), shares held, liquidation-preference application order, participation, per-share distribution after dilution, total recovery amount, MOIC, and IRR (based on cash flows by investment timing).
- When the liquidation-preference stack is large, state the range in which the common-share distribution becomes 0. Do not talk about returns from enterprise value alone.
- Mark probability-weighted expected values as assumptions. Present scenario probabilities with their basis (company state, market, comparable transactions), and do not write them as confirmed forecasts.
- State excluded items such as taxes, fund fees, and exchange rates. If inclusion changes the conclusion, raise it as a principal decision point.
- Attach source grades to comparable-transaction and valuation evidence. Distinguish the company's hoped-for price from actual transaction prices.

## 6. Board Material Analysis

- Treat board materials as company claims. Cross-check the plans and forecasts in the previous board materials against this period's results to see achievement rates and repeated shortfall patterns.
- Catch KPI definition changes: if the denominator, inclusion scope, or recognition basis changes, mark that year-over-year and quarter-over-quarter comparisons break.
- Build the pre-board-meeting question list: cash/runway, revenue basis, customer concentration, financing plan, and core risks. Write questions in verifiable form.
- Post-board-meeting records follow the meeting-notes module. Separate decisions, action items, and whether dissenting opinions were recorded.
- For companies where the principal is a board director, first confirm the scope of conflicts of interest and confidentiality. The principal decides the scope of board materials that can be moved to the team-share layer.

## 7. Claim Ledger Fields (Portfolio-Specific)

Add the following to the common ledger fields.

| Field | Content |
|---|---|
| As-of point | Material date, financial as-of month, cap-table as-of date, last contact date |
| Source type | Board materials / investment document original / company report / tracker / public announcement / single internal source |
| Recalculation | Formulas, input values, and results for ownership percentage, runway, and returns |
| Vs. plan | Results vs. prior plan/forecast, whether shortfalls repeat |
| Rights and deadlines | Relevant rights clause, exercise deadline, notice obligations |
| Severity | Size of the red flag, impact on conclusions/cash/schedule, mitigation and confirmation method |
| Confirmation method | Direct company inquiry, document review, or third-party confirmation — which closes it? |

If items directly tied to judgment, such as cash, runway, ownership percentage, and rights, are single-source or unresolved, do not recommend Level 2; present direct company confirmation as the next action.

## 8. Deliverables

- Per-company status briefing (Korean): sales status, financials and runway, ownership percentage, rights and deadlines, exit scenario table, unresolved items, and next actions. Follow the `deal-ops` briefing format.
- Board meeting notes: the meeting-notes module deliverables (English and Korean DOCX, Key Questions).
- Exit scenario table: show assumptions, formulas, and per-scenario recovery amount, MOIC, and IRR together.
- Follow-on investment / bridge / M&A check memo: separate what is verified, what is unresolved, options, and items requiring the principal's decision. Do not attach pass/fail labels.
- State author attribution, the as-of date, and the scope of materials accessed. Do not create v2/v3 files; overwrite the original.

## 9. Review Checks

1. As-of-point review: Does every core figure carry an as-of date, and are stale materials not written as current?
2. Recalculation review: A verifier who is not the producer independently recalculates ownership percentage, runway, and returns.
3. Original cross-check: Cross-check equity and rights against the investment document originals, and sales figures against the original tables in the board materials. Do not trust conversions alone.
4. Four objective reviews: suitability (does it answer the principal's judgment needs), appropriateness (board confidentiality and sensitive-information scope), reliability (source grade and recency), and truthfulness (are company reports promoted to facts?).
5. Verification-gate review: For operations briefings apply `deal-ops` Tier 1 (pass 0.90, with warnings noted); for board meeting notes apply `meeting-notes` Tier 2 (pass 0.95, block if short).
6. In the report, include the verification-gate score, the tier standard, and the claim counts (verified / partial / unresolved).

## 10. Internal-Only Layer vs. Team-Share Layer

- **Internal-only (principal only)**: Red-flag severity, exit and sale negotiation judgment, follow-on investment intent and price sense, internal board discussions, management evaluation, and sharing-quality evaluation.
- **Team-share layer**: The cleaned-up status briefing. Do not carry internal severity and negotiation framing over as-is. Write unresolved items centered on facts and confirmation methods.
- Handle board-material originals and the cap table only through authorized local paths; the principal decides the team and external sharing scope.
- For inquiries and requests sent to the company, separate drafting from sending. Send only after the principal's approval.

## 11. Principal Decision Points

- Whether to inquire directly with the company CEO/CFO about cash, runway, and financing/M&A progress, and approval of timing and wording.
- Whether to participate in follow-on investment or a bridge and at what size, and whether to exercise pro-rata rights.
- The stance to take in exit/M&A discussions, and whether to exercise rights.
- The team-sharing scope of board materials and conflict-of-interest sharing restrictions.
- Level 2 team sharing and Level 3 external sending approval.
- Follow-up timing and owner for companies with no contact for a long period. The PM agent presents the gap period and risks; the principal sets the timing.
