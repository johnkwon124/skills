# Work Module 2: Due Diligence

> Common principles follow `../PRINCIPLES.md`. This module defines only the inputs, verification, deliverables, and decision points specific to formal due diligence and the stage immediately before it.
> Connected skills: the report immediately before detailed review is `pre-diligence-report` (11 chapters, Tier 2), operations and tracking are `deal-ops` (Tier 1), and review is the verification gate. This module is a layer that adds data-room and financial-model diligence on top of those, and it does not weaken the gates of the existing skills.

## 1. Scope and Stage Distinctions

- **Pre-diligence**: Using public materials and meeting records, answer "should we start formal diligence, and what should we verify?" Begin only after approval of `pre-diligence-report` Gate 1 (3 core questions, structural issues, fixed collection fields).
- **Formal due diligence**: Objectively analyze and review the data room, financial model, contracts, and technical materials. Company-provided materials are the primary input, but do not promote company claims to facts.
- Sourcing/initial screening, sector-wide market maps, and one-page summaries are not this module. Route each to the relevant skill.
- Before starting diligence, fix: the core investment questions to answer, the decision timing, the scope of review and exclusions, the list of materials with access rights, and items requiring external experts or business-unit confirmation. Do not begin an exhaustive review whose scope is undefined.

## 2. Inputs and File-Reading Optimization

Inputs: data-room file list, financial model (xlsx), pitch deck, contracts and term sheets, cap table, customer and revenue materials, technical validation materials, existing meeting notes and pre-diligence reports, and public primary sources.

Apply the file-reading rules (common to all agents, per the principal's instruction) as-is.

- Principle: "not reading" comes before conversion. Look only at the table of contents, titles, and headers first, and read only the parts needed. Do not read a large file in full.
- xlsx: Spreadsheet-to-markdown conversion tools are prohibited. First identify sheet names, sizes, and headers, and extract only the needed ranges as values. Check formulas separately from values, examining only formula cells.
- docx: Convert to markdown to read, but for documents where tables are central, extract the tables separately and cross-check against the original.
- pptx: Title list first; view only slides with numbers as images.
- Text-based PDF: Use a conversion that preserves structure and select only pages with many tables. For scanned PDFs, OCR first.
- Charts and images: View them directly as images. Do not extract only the numbers via OCR.
- Cache converted versions and do not re-convert or re-read the same file. For documents where numbers change the conclusion, do not trust the conversion alone; cross-check the original tables.
- Build the data-room inventory first: file name, date/version, type, range read, and files not read with reasons. Do not report a partial review as if it were exhaustive.
- Connect external links and files to a deal only after directly opening and confirming their substance. Do not attribute by temporal proximity or speculation (the pre-verification principle of `deal-ops`).

## 3. Collection Scope

- Company materials: financial statements and model, revenue/customers/pipeline, contracts (customer, supply, license, lease), cap table and shareholder rights, IP and patents, regulation and certification, litigation and debt, organization and key personnel.
- External cross-checks: filings and regulatory records, public materials from customers and competitors, raw market-size data, industry benchmarks such as price and lead time, and counter-evidence (delays, terminations, disputes, signs of financial deterioration).
- Collection fields are based on the list fixed at Gate 1, and empty fields are explicitly marked "no materials." Do not fill missing materials with estimates.
- Maintain a list of inaccessible and unprovided materials. Non-provision itself may be a signal, but do not assert the reason; leave it as a confirmation-request item.

## 4. Financial Model and Scenario Verification

- Look at model structure first: separation of input-assumption cells from calculation cells, hard-coded numbers, circular references, hidden sheets and rows, version date, and who prepared it.
- For core formulas, extract and check only the formula cells, separate from values. Prioritize revenue recognition, margins, cash flow, runway, funding needs, and the valuation linkage.
- Recalculate all derived numbers with a script/calculator. Leave input values, formulas, units, periods, and denominators in the ledger. Do not quote model outputs as-is.
- Assumption verification: cross-check growth rates, price, utilization, yield, customer conversion rates, and hiring pace against past performance, contract evidence, and industry benchmarks. Separate evidence grades: contract/measured, company plan, vendor benchmark, and convention/estimate. Use vendor benchmarks only as reference values.
- Scenario analysis: Set at minimum Base / Downside / Upside, and state explicitly which assumptions change and which do not in each scenario. Focus sensitivity on the 2-3 variables that change the conclusion (e.g., revenue start timing, unit price, financing size).
- Cash verification: Separate current cash, monthly burn, debt and lease obligations, and committed spending to recalculate runway. Distinguish financing plans as confirmed / under discussion / hoped for.
- For core figures with small samples or insufficient evidence, do not draw a conclusion; mark them HOLD and put the additional materials needed for judgment into the confirmation items.
- If the model disagrees with data-room source materials (contracts, invoices, bank balances, etc.), prioritize the source materials and record the difference in the ledger.

## 5. Objective Data-Room Analysis

- For each document, check: author, date, version, whether it is a company claim or third-party verification, and whether it contradicts other documents.
- For contracts, structure only the core clauses: parties, term, amount and payment terms, termination and renewal, exclusivity and priority rights, penalties, and change of control. Do not assert conclusions on clauses requiring legal interpretation; raise them as confirmation items.
- Classify customer materials by contract status, not logo count: paid contract, pilot, LOI, under discussion. Calculate revenue contribution and concentration.
- For technical materials, record the measurement conditions of performance figures (sample, period, environment, whether third-party verified) together with the figures. Performance figures without conditions are used only as company claims.

## 6. Claim Ledger Fields (Diligence-Specific)

Add the following to the common ledger fields.

| Field | Content |
|---|---|
| Evidence grade | Contract/measured / filing or primary source text / secondary reporting or database / company plan or claim / vendor benchmark / estimate |
| Source location | Data-room file name, sheet and cell range, contract clause, page |
| Recalculation | Formula, input values, recalculation result, difference from model output |
| Assumption sensitivity | If this assumption wavers, how do the conclusion, valuation, and runway change? |
| Counter-evidence | Materials that weaken the same claim and their severity |
| Confirmation method | Company inquiry, third-party confirmation, expert review, or additional materials request — which can close it? |
| Status | Verified / partially verified / unresolved / HOLD / materials not provided |

If a core claim (revenue, cash/runway, customer contracts, technical performance, equity and rights) is unresolved or on HOLD, do not recommend Level 2. Conclusion sentences do not go beyond the ledger status.

## 7. Deliverables

- Pre-diligence stage: A Korean DOCX in the `pre-diligence-report` format plus a PDF with identical content, footnote sources, SWOT, Funding & Deal Dynamics, structural issues, and a confirmation checklist.
- Formal diligence stage: A diligence review document (answers by core question, financial-model review, scenario table, data-room inventory and unprovided-materials list, confirmation-request list). If the principal has specified a format, follow it; if not, write centered on the core questions.
- Numeric tables show input assumptions, formulas, and sources together. Do not create tables with conclusions only.
- Include author attribution and state sources, the as-of date, and the scope of materials accessed. Do not create v2/v3 files; overwrite the original.

## 8. Review Checks

1. Inventory cross-check: Do the files read / not read and the inaccessible materials match the report?
2. Numeric recalculation review: A verifier who is not the producer independently recalculates core derived numbers.
3. Four objective reviews: suitability (does it answer the core questions), appropriateness (scope, sensitive information, suitability for external sharing), reliability (evidence grade, recency, independence), and truthfulness (consistency with the meaning of source materials, no promotion of claim strength).
4. Mandatory counter-evidence collection: Were materials that weaken the investment thesis found, and was severity assigned?
5. Verification-gate review: For pre-diligence reports apply Tier 2 (pass 0.95, block if short); for operations briefings apply `deal-ops` Tier 1 (pass 0.90, with warnings noted). For formal diligence review documents, default to Tier 2 as they bear directly on the investment decision.
6. In the report, include the verification-gate score, the tier standard, and the claim counts (verified / partial / unresolved / HOLD).

A verification-gate block is a document-delivery gate. The final judgments on whether to invest, whether to continue diligence, and whether to share with the team are the principal's. The PM agent presents what is verified, what is unresolved, risk severity, options, and next actions separately.

## 9. Internal-Only Layer vs. Team-Share Layer

- **Internal-only (principal only)**: Red-flag severity, negotiation leverage and price judgment, suspicion items not yet raised with the company, sensitive evaluations related to the firm's business units, sharing-quality evaluation, and details of verification-gate findings.
- **Team-share layer**: The cleaned-up diligence document. Do not carry internal severity and negotiation framing over as-is. Write unresolved items centered on facts and confirmation methods.
- Handle sensitive materials such as data-room source materials and the cap table only through authorized local paths, and proceed with external sending or sharing only after the principal's approval, with recipients and scope fixed.
- Do not use the firm's business-unit synergy as a differentiator or as underwriting grounds. Organize technical items requiring business-unit confirmation only as factual confirmation questions.

## 10. Principal Decision Points

- Gate 1: Approval of the target company, the 3 core questions, structural issues, and collection fields. Do not start research before approval.
- Expanding diligence scope, engaging external experts, and whether to request sensitive materials from the company.
- Whether to draw a conclusion while core figures are on HOLD, or wait for additional materials.
- Whether to deliver as an exception when the verification gate falls short of Tier 2.
- Level 2 team sharing and Level 3 external sending approval.
- The investment judgment itself and the term-sheet and price-negotiation direction. The PM agent presents options and evidence; judgment is the principal's.
