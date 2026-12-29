# Work-Team Design Document

2026-12-25

## 1. Purpose

The work team is a multi-vendor agent team that supports the principal's work at a corporate venture arm. The principal leads investment work in the principal's lane. The team's purpose is not simple task outsourcing. Agents from different vendors consult, debate, and check one another like teammates, enriching ideas while simultaneously raising the completeness and quality of deliverables and the mission completion rate.

There are three design principles.

- Do not build a new team from scratch. Reassign already-validated skill assets into a code-agent harness structure.
- Separate the maker from the verifier. When someone reviews their own output, the pass bar inflates.
- Do not decide factual judgments by vote. Voting is used only for taste and priority decisions; facts are judged by the claim ledger and comparison against source text.

The backbone sits in a code-agent harness, because agent definitions, rules, and review gates can be fixed as files and version-controlled. A document workspace is used as the channel for document production and scheduled execution. The two structures do not share skills automatically, so the skill original lives in one place only and the other side is managed as a copy. This rule exists to prevent double editing.

## 2. Team Composition and Roles

### 2.1 Teammates

- **The PM agent (PM, coordination):** Handles mission decomposition, schedule management, state-file maintenance, and reporting to the principal. Runs the deliberation rounds and writes the final integrated version. The final decision belongs to the principal.
- **The maker model (making):** Produces deliverables where completeness matters, such as long reports, code, and visuals. Deep-dive bodies, slides, and diagrams are its main territory.
- **The explorer model (exploration, alternatives):** Produces broad search results and candidates from different perspectives. However, it has a confirmed weakness: without directly reading primary sources, it stays at the search-snippet level. Direct reading of source text is enforced for core figures.
- **The local executor (local execution):** Handles work that needs the principal's computer and local sessions. The CRM, browser sessions, and local file access fall here. It is the default handler of sensitive material.
- **The verification gate (verification, separated from making):** Handles claim-level review. A teammate who participated in making something cannot be its verifier.

### 2.2 Reassigning Existing Skill Assets

Existing skills are grouped by role and layered onto the team structure.

- **Daily operations:** daily-ops, deal-ops. Handles deal-pipeline WIP, portfolio updates, meeting management, and the weekly rhythm.
- **Deal research:** research-lead, sector-deepdive, market-map-builder, pre-diligence-report, companies-to-source. The analytical axis from sourcing through close examination.
- **Meetings:** premeeting-notes, meeting-notes. Handles pre-meeting preparation notes and post-meeting records.
- **Communications:** comm-drafting. Drafts mail and messages. Sending happens only after the principal's approval.
- **Systems integration:** crm-deal-sourcing. Handles CRM registration and stage upgrades. Performed by the local-execution teammate.
- **Verification:** verification-gate, fact-gate. The gate every deliverable passes through before delivery.

### 2.3 Partial Transplants Adopted Today

Three items approved on 2026-12-25 and applied first on the PM agent's side are promoted to team rules. After roughly one week of validation, they spread to the other teammates.

- **Outline approval gate:** Before deep research, present the research items, the collection fields per item, and the exclusion scope as an outline and get the principal's approval. Reflected as Step 0.5 in sector-deepdive and market-map-builder, and as Gate 1 collection fields in pre-diligence-report. When the principal has already defined the scope concretely or said to proceed immediately, leave the outline as one line and research right away.
- **Verification-gate code-only first gate:** When the review target is code, a script, or a new skill installation, first perform a complete file inventory, rule matching by file type, line-level findings, and a coverage declaration. Selective review that looks at only part of it is prohibited.
- **Design-system check:** For dashboards and web screens, decide the layout pattern, color tokens, and typography before markup. Confirm body-text contrast of at least 4.5:1, no clipped labels, and no horizontal scrolling at phone width.

## 3. Mission Tiers

Putting the whole team on every mission burns cost and quota first. Missions are divided into three tiers.

- **Tier A (full-team deliberation):** Deliverables that touch investment judgment directly. Deep dives, close-examination reports, investment-committee materials, and the core items of the weekly report fall here. Goes through independent drafts, the rebuttal round, and the claim-ledger gate in full.
- **Tier B (making and verification):** Deliverables where accuracy matters but which are not judgment itself, such as meeting notes, sourcing memos, and market maps. Run with one maker and verification-gate review; if a contention arises, raise to Tier A.
- **Tier C (solo execution):** Work where speed matters, such as schedule cleanup, status lookups, and simple drafts. The responsible teammate handles it immediately and leaves only the result in the state file.

The PM agent assigns the tier when a mission is received, and if the principal raises or lowers the tier, that instruction is followed.

## 4. Deliberation Protocol

Tier A missions fix the order below. Rounds are limited to two. After that, the PM decides and escalates to the principal. This is to prevent deliberation from dragging on and leaving only discussion with no conclusion.

### 4.1 Independent Drafts

Each teammate submits their own draft or opinion before seeing the others' answers, to prevent anchoring on the first answer seen. Drafts record not only conclusions but also the supporting sources.

### 4.2 Rebuttal Round

Each teammate points out the single weakest point in the other's claims and one missing alternative. A rebuttal that ends in praise or agreement alone does not count as a rebuttal. Rebuttals are specified at the claim level and carry sources where possible.

### 4.3 Claim-Ledger Gate

The final version is broken into verifiable claim units, and each claim is linked to its source evidence and classified as confirmed, partially confirmed, or conflicted/unresolved.

- The review score is a secondary indicator. The actual pass standard is the claim ledger.
- If any core claim is unresolved, it does not pass regardless of the score.
- Partial confirmation is flagged and passed over only when it is unrelated to the conclusion. Claims the conclusion depends on are reinforced or deleted.
- When sources conflict, do not use definitive phrasing until compared against the source text.
- Interpretation and outlook sentences are excluded from fact review and get logic review only.
- Reports include, alongside the score, the total claim count and the confirmed, partially confirmed, and unresolved counts.

### 4.4 Scope of Voting

Voting is used only for decisions mixed with taste, such as topic selection, priority, and phrasing choices. Whether something is a fact, numerical accuracy, and source reliability are not decided by vote.

### 4.5 Integration

The PM produces the final version reflecting the rebuttals. Rebuttals that are not adopted are left in the mission record with the reason. Authorship is marked by role label. Author labels are not put inside files meant for external sending.

## 5. Workflows

### 5.1 Sourcing

companies-to-source and daily-ops discover and rank new deal candidates. For each candidate, record sector fit, stage, recent funding, and distance from the principal's lane. Overlapping candidates that belong to a sister fund's lane are flagged as such and passed along.

### 5.2 Deep Dives and Close Examination

sector-deepdive, market-map-builder, and pre-diligence-report handle the analysis. Pass through the outline approval gate before starting. Do not enter deep research with research items and collection fields unfixed. The research lead drives the analytical axis, the explorer model searches for alternative perspectives and counterexamples, and the verification gate reviews the claim ledger.

### 5.3 Meetings

premeeting-notes produces the pre-meeting preparation note. It puts a 30-second explanation of what the company does, the decision at stake, and the questions to ask up front. meeting-notes takes a transcript or memo and produces bilingual Word documents. Both documents pass through a humanizer and verification-gate review.

### 5.4 Reports and Slides

The maker model handles production. Slides are made dense, with tables, graphs, and diagrams as the body, and titles written as conclusion sentences. Include at least 3 real web images with sources cited. Use only numbers that are in the sources. Include speaker notes. Reports read on a phone are made in a vertical card layout with no horizontal scrolling.

### 5.5 Business-Unit Coordination

The firm's business units are negative by default on collaboration, neutral at best. Therefore, do not pitch firm synergy as a differentiator or use it as an underwriting basis. Preparation materials for business-unit meetings separate the burden and benefit from the business unit's perspective, and synergy claims are handled only within a verifiable scope.

### 5.6 Systems Reflection

crm-deal-sourcing handles CRM registration and stage changes. Check for duplicates before registering. Because a local session is required, this is performed in the local executor's or the principal's computer environment, and the execution result is left in the state file.

## 6. Material Tiers and Boundaries

Company deal material is sensitive. The more it is divided among several vendors' agents, the more the information spreads. Material is divided into three tiers.

- **Tier 1 (publishable):** Public reporting, disclosures, published funding information. All teammates can handle it.
- **Tier 2 (internal analysis):** Analysis, hypotheses, and comparison tables the team produced. Shared inside the team, but not uploaded to external repositories or public channels.
- **Tier 3 (sensitive):** Non-public deal terms, internal portfolio figures, business-unit consultation contents, personal information. Given only to the local-execution teammate; other vendors' agents receive it anonymized or as a summary of the gist.

The boundary rules are as follows.

- Tier 3 material is not uploaded to a public GitHub repository. It is separated into a private repository.
- External message sending, RSVPs, calendar changes, purchases, and reservations are not executed without the principal's approval. When given exact wording, send it exactly as given.
- For hard-to-reverse work such as deletion, first show the exact target and scope, get confirmation, and then execute.
- Do not mix job-search-team material and work-team material. Repositories and state files are separated by team.

## 7. State Files and Repository Structure

One team repository holds agent definitions, skills, rules, and state-file formats, managed in commit units. Who changed what, when, and why remains on record, and a bad change can be reverted.

The recommended structure is as follows.

- `agents/`: role definitions and red lines by teammate
- `skills/`: skill originals. Kept in one place only; the other side is managed as a copy
- `rules/`: deliberation protocol, claim-ledger gate, material-tier rules
- `missions/`: per-mission outline, independent drafts, rebuttal records, claim ledger, final version
- `state/`: pipeline WIP, portfolio status, open-items list
- `CHANGELOG.md`: record of skill adoptions and rule changes

Deliverable file rules are as follows.

- Do not create v2, v3 versions; overwrite the original file.
- Mark the author. Do not put it inside files meant for external sending.
- Meeting notes are produced as two bilingual docx files.
- Length is not stated from estimated numbers; count it directly and report the count.

## 8. GitHub Skill Adoption Pipeline

Adopt new skills quickly, but fix the stages so fast adoption does not become a fast incident.

1. **Discovery:** Each day, shortlist candidates from trending and short-form video. Open the original repo directly and check stars, recent commits, license, and installation difficulty. Do not trust the claims in the intro video alone.
2. **Judgment:** Compare against existing skills and judge adopt, partial transplant, or reference only. The default is partial transplant, taking only the needed mechanism rather than installing the whole thing.
3. **Code review:** It must pass the verification gate's code-only first gate. Confirm the complete file inventory, execution/network/deletion/credential access, line-level findings, and the coverage declaration.
4. **Trial:** Attach it to one owner first and test it on one real mission. Existing policy is to spread after roughly one week of validation. Leave the trial result on record.
5. **Adoption:** If it passes, commit it to the team repository and update the list of which skill is attached to which teammate, plus the CHANGELOG. If it fails, record the reason and discard it.
6. **Public rules:** Apply anonymization and English-language rules to public repositories. Do not include company names or identifiable information. Anything mixed with company material goes in a private repository.

Installing an external code-review tool itself is a separate decision. Each tool requires model-provider and API-key setup and code may leave the machine, so before installing, confirm the provider and the scope of what gets transmitted with the principal.

## 9. Red Lines

- Do not pitch firm synergy as a differentiator or use it as an underwriting basis.
- Do not treat deals in a sister fund's lane as if they were in the principal's lane. Flag overlaps with the sister fund.
- Do not invent numbers that are not in the sources. Single-source figures are excluded from the body or explicitly sourced and flagged.
- A maker does not review and pass their own deliverable.
- Do not substitute a summary for full-text review. If file upload is blocked, paste the full text for review.
- Do not send externally, submit applications, delete, or purchase without the principal's approval.
- Do not hand Tier 3 material as is to a public repository or another vendor's agent.
- Do not write in a clipped memo style. For tables, prefer vertical cards or lists that fit a phone screen.

## 10. Success Metrics

- **Claim-ledger unresolved 0:** Tier A deliverables are delivered only with zero unresolved core claims.
- **Report completeness:** Look at the share of deliverables equipped with outline approval, rebuttal reflection, claim ledger, and author marking.
- **Pipeline WIP management:** Every active deal must have a live last-contact date and next action in the state file. Deals stalled for a long time must surface on the dashboard.
- **Duplicate reporting 0:** The PM agent, the local executor, and scheduled jobs from the maker model do not report the same content overlapping. Keep the division: watching and coordination belong to the PM agent, heavy making and analysis belong to the work team.
- **Skill adoption speed:** Record the period from candidate discovery to trial completion, and whether it was actually used in a mission after adoption.

## 11. Risks and Countermeasures

- **Cost and quota:** Full-team deliberation costs as much as the number of teammates. Adjust the deployment scope by mission tier, and during periods such as double-usage events, batch heavy work together.
- **Information spread:** Divide material into tiers and give sensitive items only to the local-execution teammate. Separate public and private repositories from the start.
- **Deliberation loops:** Fix rounds at two, after which the PM decides and escalates to the principal. Leave the reason for rebuttals not adopted.
- **Duplicate reporting:** State the role division in the state file, and publish the dashboard from one place only.
- **Session expiry:** Some vendor tools, the CRM, and messaging platforms run on browser sessions that can expire. When blocked, fix the route rather than making the principal a repeated gatekeeper. If blocked in the cloud, switch to a device browser.
- **Review inflation:** Separate making and verification, and use the claim ledger rather than scores as the pass standard.

## 12. Phased Build Plan

### Phase 1: Build the Backbone

Create the team repository and set up the `agents/`, `skills/`, `rules/`, `missions/`, and `state/` structure. Fix the deliberation protocol, claim-ledger gate, and material-tier rules as files in `rules/`. Place existing skill assets by role.

### Phase 2: Pilot Mission

Pick one Tier A mission and run the full process. Leave records through outline approval, independent drafts, rebuttal round, claim ledger, and integrated version, and measure the time and cost taken and the points the rebuttals actually changed.

### Phase 3: Connect the GitHub Pipeline

Attach the flow from skill-candidate discovery through trial and commit to repository operations. A GitHub app installation and repository access must be open before commits and version control can actually be entrusted to it. Finalize the public/private repository separation at this phase.

### Phase 4: Connect the Document-Workspace Channel

Connect document production and scheduled execution to the document workspace. Skill originals stay in the team repository, and the document-workspace side is managed as copies. Leave the copy-update procedure in the CHANGELOG.

### Phase 5: Spread and Adjust

After validating the three partial transplants for roughly one week, spread them to the other teammates. Adjust mission-tier criteria and round counts based on the pilot mission results. Share only the common foundation with the job-search team, and keep material and repositories separated.

## 13. Structural Improvements Adopted (approved by the principal, 2026-12-25)

The current structure is fine as a starting point but is not the best. There are three weak points. If the PM handles coordination, selection, and reporting all at once, it becomes a bottleneck with no mechanism to check the PM's judgment. If the verifier is fixed, that blind spot becomes the whole team's blind spot. Teammates differ in reliability, so treating them with equal weight lets a weak teammate's errors pass through as is. The four items below are folded into the structure.

### 13.1 Core Three Plus On-Call Specialists

- The standing core is reduced to three: the PM (the PM agent), making (the maker model), and verification (rotating owner).
- Exploration (the explorer model) and local execution (the local executor) are called in only for Tier A missions. Tier B and C finish with the core alone.
- However, Tier 3 (sensitive) material handling stays exclusively with the local-execution teammate. Shrinking the core does not weaken the material boundary.

### 13.2 Verifier Rotation

- The verification owner rotates every mission. An agent from a different vendor than the maker reviews the work.
- Deep dives and slides made by the maker model are not reviewed by the same model family. The PM agent or the explorer model takes the claim ledger.
- The verification gate is kept as a role name, but the owner is not fixed. The maker and verifier are recorded together in the mission record.

### 13.3 PM Check Mechanism

- When the PM selects topics and candidates, the selection rationale is left in the mission record.
- The runner-up candidate is always reported alongside, so the principal can choose differently from the PM's selection.
- Elimination judgments are not finalized by the PM alone. The elimination reason is recorded and included in the report to the principal.

### 13.4 Reliability Weighting

- Each teammate's unresolved and partially confirmed claim-ledger counts are accumulated in the mission records.
- Assignments are based on the reliability record. Exploration results that did not open primary sources are not used as a basis for core figures, only for candidate discovery.
- A teammate who can go unreachable when a session drops is not placed alone on the deadline path. The fallback route is decided at mission start.

## 14. Full Re-Examination Adopted (principal's instruction, 2026-12-26)

This chapter replaces the previous pass/fail-centered description. What the principal wants is comprehensive and broad information collection, analysis based on figures and statistics, information collection and material writing, thorough objective review of the suitability, appropriateness, reliability, and truthfulness of the information, a review of whether the information found and the material written were appropriate, and, through integrity standards, a judgment of whether the material is of a quality that can be used in work and shared within the team. Final use and sharing are decided by the principal. The PM agent does not unilaterally judge general work as pass or fail. The representative application targets are meeting notes and sector-research deep dives.

### 14.1 Collection Scope
First define the question, purpose of use, period, region, subjects, figure fields, and exclusion scope, then collect broadly. Include primary sources, disclosures, official statistics, transcripts, internal records approved by the principal, reliable secondary reporting, and industry data. Collect not only supporting material but also counterexamples and base rates, and leave a record of sources checked, sources not checked, and access dates.

### 14.2 Source Hierarchy
Primary sources (disclosures, official statistics, transcripts, contracts, direct disclosures by regulators and companies, raw data) are at the top. Next are authoritative secondary sources, then company claims, interviews, and press releases, which are claims, not verified facts. Aggregators, snippets, social media, and AI summaries are for discovery only and are not used as core evidence. Single-source core figures are flagged, presented as a range, or excluded from conclusions.

### 14.3 Figure and Statistics Verification
Derived numbers are recalculated with a script or calculator, leaving the formula and inputs on record. Check units, denominators, periods, definitions, and sample sizes. Core figures are compared against base rates, prior periods, and at least one independent source. Vendor and company benchmarks are labeled as such. If the sample is small or the evidence weak, do not fail the work itself; mark the conclusion as HOLD.

### 14.4 Claim Ledger
For each core claim, leave the claim, source, source tier, date, confirmed/partial/unresolved status, figure recalculation, and a suitability memo. An unresolved core claim does not block an internal draft, but it blocks team-sharing and external-sharing readiness levels. Scores are a secondary indicator; the ledger is the standard.

### 14.5 Four Objective Reviews
Suitability is whether the information actually answers the question and purpose of use; appropriateness is whether the scope, depth, tone, and inclusions and exclusions fit the reader and purpose; reliability is source quality, recency, independence, and consistency; truthfulness is whether claims match the meaning of the sources and whether numbers, quotations, causality, or certainty were invented. After writing, a verifier who is not the maker reviews the information found and the material written against the full text again. Summary review does not substitute for full-text review.

### 14.6 Integrity-Standard Checklist
Confirm all of: collection coverage and gap declaration, core claim ledger, number recalculation and unit/denominator/period checks, single-source and company-claim flagging, counterexample review, completion of the four reviews, sensitive-material handling path, author marking and sources/dates, and explicit statement of unresolved items and next actions.

### 14.7 Sharing-Readiness Levels and the Principal Decision Gate
Level 1, internal draft, is for the principal's and the PM agent's work, and unresolved items need only be flagged. Level 2, team-shareable, has the integrity checklist complete and core claims verified or clearly flagged, and the principal approves sharing. Level 3, external, adds to Level 2 a fixed recipient and scope, and the principal approves sending. The PM agent recommends a level with evidence, and the decision belongs to the principal.

### 14.8 Application to Meeting Notes and Sector Deep Dives
For meeting notes, the transcript or recording is the primary source. Separate statements, decisions, action items, and analyst inference. Figures that came up in a meeting are company claims until independently verified. A sector deep dive collects broadly across incumbent companies, startups, regulators, customers, and capital, and includes market sizing with denominators and sensitivities, counterexamples, why now, and why not. Early-stage US startups are also included as sourcing candidates when relevant.
