---
name: pitch-day-sourcing
description: >
  Analyses an accelerator pitch-day document link, extracts the startup list, enriches each
  company with sector, CEO, professional-network profile, website, investors, and funding
  through web research, filters to North America (USA and Canada), and saves a formatted
  Excel file with event title and headers. Includes fact-checking and VC-angle key bullets.
  Use when a shared pitch-deck or pitch-day document URL arrives with an analyse, organise,
  sourcing, outreach, or spreadsheet request, when asked for a pitch-day list or startup list,
  or when several such links are given at once for sequential processing.
---

# pitch-day-sourcing

Analyses an accelerator pitch-day document and auto-generates a VC sourcing Excel file.

## Phase 1: Open the link and extract data

### 1-1. Open in the browser
Open the document link with browser automation and confirm the content visually with a screenshot after loading.

### 1-2. Capture the full list by scrolling
Check whether the document is table-shaped or slide-shaped:

**Table shape** (spreadsheet layout):
- Check the page count, for example "1/2"
- Scroll down capturing every row, verifying by screenshot as you go
- After the last row, repeat identically on the next page if one exists

**Slide shape** (pitch deck):
- Page through slides capturing company name, description, country, and funding
- Usually the right-arrow control or keyboard arrow

Fields to extract: number, company, brief summary, raised amount, country, and university when present.

### 1-3. Confirm event metadata
Always confirm from the document header, for the Excel title:
- **Event name**: for example "University Pitch Day 2026", "Corporate Innovation Program"
- **Date**: for example "4/15/2026"
- **Audience or host cohort**: for example a university alumni group, "Batch 12"
- **Organising institution**: the accelerator or program name

## Phase 2: North America filtering

Include: country is USA, US, United States, Canada, or CA.
Exclude: UK, EU countries, Asia, Middle East, and other non-North-America companies.

When country is missing, judge from the brief summary context or mark "needs confirmation". Memo the filtering result: M North America companies out of N total.

## Phase 3: Web research (batched)

Research each North America company by web search, three in parallel for efficiency.

Search strategy:
1. **CEO and profile**: company name plus CEO, founder, professional-network, and a core keyword
2. **Website**: company name plus startup, official website, and a core keyword
3. **Investors and funding**: company name plus funding, investors, seed round, Crunchbase

Search quality principles:
- Prevent same-name confusion by including one or two core technology keywords from the brief summary in every query
- Prefer Crunchbase, PitchBook, professional-network, and official website results
- Mark missing information "N/A"; never guess or invent
- When the document's raised amount differs from search results, the document figure governs

## Phase 4: Sector classification and key bullets

Sector classification pairs (English sector, second-language sector):
Agentic AI / Enterprise AI; Healthcare AI; Biotech / Drug Discovery; Life Sciences / Regulatory AI; Sales AI / GTM; AI Infra / Dev Tools; Cybersecurity; Data and Analytics; FinTech / RegTech; EdTech / Causal AI; Supply Chain / Logistics; Energy / Climate / Fusion; Defense Tech / Hardware; Space Tech; Blockchain / Web3; GovTech / Civic AI; Mining / Critical Minerals.

Key bullets: 2-3 bullets per company carrying VC-angle analytical insight, not a mere fact list. Use verified information only and mark speculation as an estimate. Restrain biased adjectives and keep an objective stance.

Bullet composition order:
1. **Core business**: what problem, solved how
2. **Differentiation or traction**: competitive edge, customer count, ARR, or key partnership
3. **Team or investment signal**: founder background, notable investors, accelerator selection history

## Phase 5: Excel file generation

Filename rule: `[Organiser]_[EventNameShort]_[MMDDYYYY]_NA_Startups.xlsx`, for example `Accelerator_University_Pitch_Day_04152026_NA_Startups.xlsx`.

Structure:
- **Row 1, event main title**, merged across all columns: dark navy background (#0D2137), white bold Arial 13pt, content "[Organiser] | [Event name] - North America Startup Sourcing List"
- **Row 2, subtitle**, merged: dark navy background, white Arial 10pt, content "[Audience institution] | [Date] | M North America (USA/Canada) companies with sector classification, CEO profile, and investor information"
- **Row 3, column headers**: navy background (#1F3864), white bold Arial 10pt: number, Company, Sector (EN), Sector (second language), Key Bullets, Website, CEO Name, CEO Profile, Raised, Investors, University, Country
- **Row 4 onward, data rows**: even rows light grey (#EEF2F7), odd rows white

Column widths: number 4, Company 20, Sector EN 28, Sector second language 22, Key Bullets 55, Website 25, CEO Name 22, CEO Profile 42, Raised 12, Investors 38, University 10, Country 8.

Formatting: Arial (headers 10pt bold, data 9pt), data row height 65pt, freeze panes below row 3, auto-filter on row 3, thin grey borders (#CCCCCC), centre alignment for number, Raised, University, and Country, left alignment elsewhere. Build with openpyxl: merged title cells with centred white bold text on the navy fill, then subtitle, headers, and data rows, with freeze panes and the auto-filter set before saving.

## Phase 6: Fact-check checklist

- No invented or guessed figures
- CEO name is the actual CEO or founder, with no title confusion
- Website URL is the company's official site, not a same-name company
- Profile URL belongs to that person
- Document-versus-search raised-amount differences marked as document-based
- No North America filter misclassification
- Empty cells marked "N/A"

## Phase 7: Save and completion report

Save to the workspace sourcing folder. Report format:

```
[Event name] sourcing complete

- Total companies: N | North America: M (K non-North-America excluded)
- CEO profiles secured: X of M
- Websites secured: Y of M
- Investor information secured: Z of M

Notable companies (against the investment thesis sectors):
- [Company] - [sector fit plus investor signal plus traction, one line]
- [Company] - [one-line summary]

[File link]
```

## Multiple links

When several document links are given: process each sequentially through Phases 1-7, generate a separate Excel file per event, reuse existing data when a researched company reappears, and close with a combined report of links processed and unique company count.

## Error handling

| Situation | Response |
|-----------|----------|
| Document requires email authentication | Notify the user and skip that link |
| Company information search fails twice | Mark "N/A" and move to the next company |
| Page loading delay | Wait 3 seconds and retry once |
| Suspected same-name company confusion | Mark the bullet "needs confirmation" |
