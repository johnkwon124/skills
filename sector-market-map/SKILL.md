---
name: sector-market-map
description: >
  VC sector research skill. Takes an investment sector (agentic AI, data center, energy,
  AI infrastructure, climate, and similar), then runs web research, company discovery, and a
  three-axis evaluation (investors, founders, partnerships) to produce an Excel market map
  plus a DOCX sector report. Use for sector research, market maps, sector overviews, deal
  sourcing, startup discovery in a field, sector investment reports, requests for both a
  spreadsheet and a report, or questions about which companies exist or merit attention in
  a sector or theme.
---

# sector-market-map: Sector Market Map Builder

Runs deal-sourcing research on an investment sector and produces two deliverables:

1. **Excel market map**: full discovered-company list, three-axis evaluation, competitive landscape by layer, and an A-grade shortlist.
2. **DOCX sector report**: an eight-section investor analysis report.

## Workflow overview

```
Step 0:   Define the sector and research scope
Step 0.5: Outline approval gate (present research items, collected fields, exclusions; get approval)
Step 1:   Web research and company discovery (target: 6-12 companies)
Step 2:   Apply the three-axis evaluation framework, assign grades
Step 3:   Build the Excel market map (openpyxl)
Step 4:   Build the DOCX sector report (docx library)
Step 4.5: Fact-gate verification (mandatory)
Step 5:   Review and deliver
```

## Step 0: Define the sector

Confirm before researching:
- **Sector name**: for example "Solid State Transformer", "Agentic AI Infra", "Grid Orchestration"
- **Sub-theme**: which layer or position inside the sector to focus on
- **Investment stage**: any stage restriction; if none, proceed stage-agnostic
- **Region**: any regional focus; if none, global

If the user gives only a sector name, start researching immediately. Handle extra information that would affect quality as follow-up questions after the deliverables exist.

## Step 0.5: Outline approval gate

Before company discovery, present an outline and get the principal's approval. The outline states: (1) sector definition and boundaries, (2) layers and items to research, (3) fields collected per company (product, customers, funding, investors, three-axis grounds, sources), (4) excluded scope, (5) target company count and deliverable structure. Reflect any items or fields the principal adds or removes, then discover. If the principal already specified the scope concretely or said to proceed directly, leave the outline as one line in the first report and proceed.

## Step 1: Web research

Goal: discover 6-12 startups in the sector from public information only. Data integrity first; never record unverified figures.

Research order:
1. Collect recent sector news and funding announcements by web search.
2. Search each company's investors, founder background, and partnerships individually.
3. Include already-exited companies (acquired or IPO) but mark them separately.

Fields collected per company:

| Field | Content |
|-------|---------|
| Company name, founding year, HQ | Basics |
| Stage and total raised | Latest round basis |
| Core product and differentiator | Technical approach |
| Key investors (fund name and tier) | Latest round basis |
| Founder background | Prior employers, education, domain experience |
| Official partnerships | Announced contracts and collaborations only |
| Value-chain position | Which sector layer it occupies |

## Step 2: Three-axis evaluation framework

Principles:
- Ground every score in public facts. Mark estimates in Notes.
- Apply the same rubric regardless of stage.
- When information is insufficient, score low and record why.

### Axis 1: Investor profile (1-5)

Top-30 tier reference:
- **Tier 1**: Sequoia, a16z, Benchmark, Accel, Kleiner Perkins, Greylock, Lightspeed, General Catalyst, NEA, Bessemer
- **Tier 2**: Founders Fund, Khosla, Coatue, Tiger Global, Insight, IVP, Battery, Index, Redpoint, Spark
- **Tier 3**: Lux Capital, 8VC, USV, First Round, True Ventures, Menlo, Radical Ventures, Initialized, Obvious, Lowercarbon

| Score | Criterion |
|-------|-----------|
| 5 | Two or more Tier 1 funds, or Tier 1 plus a large strategic investor |
| 4 | One Tier 1 plus Tier 2 or above, or two or more from the Top 30 |
| 3 | Tier 2 centred, or a recognised climate or deep-tech specialist VC outside the Top 30 |
| 2 | Recognised institutions outside the Top 30, or mostly PE and corporate VC |
| 1 | Unverified, angels, or small seed funds only |

### Axis 2: Founder background (1-5)

| Score | Criterion |
|-------|-----------|
| 5 | Top-tier tech company or major AI lab plus serial founder, or 15-plus years as a domain expert |
| 4 | Top-tier big-tech background, or relevant-domain PhD plus startup experience |
| 3 | Solid relevant-industry career with domain experience, first-time founder |
| 2 | Technical background with only indirect connection to the sector |
| 1 | Founder information insufficient, domain experience unverifiable |

### Axis 3: Partnerships (1-5)

| Score | Criterion |
|-------|-----------|
| 5 | Official contract with a hyperscaler, major platform, or major utility, publicly announced |
| 4 | Official collaboration with a Fortune 500 company or major industry platform |
| 3 | Collaboration with a recognised startup or institution, in verifiable form |
| 2 | Partnership exists but small or low-credibility, or pilot stage |
| 1 | No public partnership |

### Grade bands

| Total | Grade | Handling |
|-------|-------|----------|
| 13-15 | **A** | Prioritise meetings |
| 9-12 | **B** | Monitoring queue; re-evaluate at next round or milestone |
| 5-8 | **C** | Hold; sector tracking only |
| 4 or below | **Pass** | Exclude |
| - | **EXITED** | Acquired or IPO complete; include as benchmark |

## Step 3: Excel market map

Stack: Python with openpyxl (`pip install openpyxl --break-system-packages`).

Three sheets:

**Sheet 1, Long List (Full Market Map)**
- Title block with sector name, date, and data sources stated
- Headers: Company / Founded / HQ / Stage / Total Funding / Value Chain Position / Customer Segment / Business Model / Core Product and Differentiator / Key Investors / Investor Score / Founder Background / Founder Score / Key Partnerships / Partnership Score / Total Score / Rating / Evaluation Notes
- Row colour by grade: A green, B yellow, C grey, Pass red, EXITED mid-grey

**Sheet 2, Competitive Landscape**
- Classify the sector into value-chain layers
- Map players per layer: company, core approach, main customers, competitive relationship, cumulative funding, key investors
- A "Key Structural Observations" block at the bottom with 5-6 investor-view items

**Sheet 3, A-Grade Shortlist**
- A-grade companies only (13 points or more)
- Columns: Company / Score / Stage and Funding / Why A-Grade / Key Risks / Recommended Next Step
- B-grade companies noted in a monitoring-queue row at the bottom

Style: Arial throughout, gridlines hidden, freeze panes at row 4, column widths set per content, thin borders on every cell, dark navy title block, mid-blue subtitle, accent-blue column headers, light-grey alternating rows.

## Step 4: DOCX sector report

Stack: a docx generation library. Eight-section structure:

```
[Cover page]
  Sector name (large) plus an investor-overview subtitle
  Date, internal research marking
  Covered-company list

1. Why this sector: the structural problem
   - Demand-supply imbalance grounds from public agency and industry data
   - Core figures table (indicator, content), sources stated in a note block
2. Core technologies and approaches
   - Technology layers in the sector, usually 3-4
   - Per-layer table: layer, representative approach, technical core
3. Differentiation factors for investment judgement
   - The 4-5 criteria separating good companies in this sector, each with explanation
4. Why now
   - Structural timing factors: technology maturity, regulation, large-player moves
5. Key investor trends
   - 8-10 VCs, corporate VCs, and PE firms investing in the sector
   - Table: investor, investment character, representative portfolio, investment angle
6. Competitive landscape
   - Per-layer positioning table: layer, representative companies, approach, main
     customers, competitive relationship, cumulative funding, key investors
   - Mark public companies with their exchange
7. Structural risks
   - Five sector-wide investment risks, tabled with detail and impact level
8. Investment view synthesis
   - Where value is captured, core verification points, exit paths, sector priorities
```

Style: Arial throughout, navy headings and table headers, blue subheadings with a bottom border, one-inch-class margins, full-width tables. Write the report body in the principal's preferred language unless specified otherwise; keep company, product, and investor names in the original English; always state sources for figures.

## Step 4.5: Fact-gate verification (mandatory, never skip)

Immediately after generating both deliverables and before presenting them, run the document-fact-gate skill. Pass both deliverable paths, the source URLs confirmed during Step 1 research, and the sector name. The gate does not block for this tier, but the call is mandatory; surface any warning alongside the Step 5 delivery.

## Step 5: Delivery

Save both files to the outputs folder and present them. Filename rules:

```
{SectorName}_MarketMap.xlsx
{SectorName}_Sector_Overview.docx
```

Deliver with a brief summary: discovered-company count and grade distribution (A, B, C, Pass), A-grade company names, and one or two core observations from the research.

## Data integrity principles

1. **Cite figures from public sources only**: international agencies, grid operators, PitchBook, official press releases, SEC filings.
2. **No estimates**: mark unverifiable numbers "N/A" or "no public information".
3. **Recency first**: funding data on announcements from the last 12 months.
4. **Minimise bias**: restrain positive and negative adjectives; fact-based description.

## Claim-level review

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved. Interpretation, outlook, and opinion sentences are excluded from fact review and checked for logic only.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
