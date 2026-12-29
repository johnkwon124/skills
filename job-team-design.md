# Job-Search Team Design Document

This is the design for a job-search team built on a code-agent harness as its backbone, with agents from several different vendors serving as teammates who consult, debate, and check one another to raise the quality of the output. It is designed separately from the work team, so that the boundary between job-search material and company material is enforced structurally.

## 1. Purpose

The purpose of the job-search team is not to collect a large number of postings. It is to identify positions the principal can realistically reach an interview for, and to raise the quality of application materials and interview preparation.

- Capture discovery speed and judgment accuracy together. Postings disappear within days, so slow deliberation is itself a failure.
- Separate the maker from the verifier. When someone reviews their own output, scores inflate.
- Make the principal's decision points explicit. The team prepares candidates and evidence; applying and sending are the principal's decisions.

## 2. Job-Search Criteria (the Starting Point for Every Judgment)

Every judgment starts from the criteria below. Calling a position good when it falls outside these criteria is a failure of the team.

- Location: Bay Area or remote
- Level: Director level or above. For investment firms, Partner level or above only. Principal is too junior.
- Compensation: base salary of $220K or more, with a total-compensation target of $400K
- Function: strategy, finance, BD, partnerships, and the principal's domain
- The Function-Axis gate sits at the very top of the evaluation. First determine whether a role is on the deals-and-partnerships axis or the finance-and-FP&A axis, and only then look at the remaining criteria. If the axis is wrong, do not recommend the role no matter how good the other terms are.

## 3. Team Composition and Roles

| Teammate | Affiliation | Role | Weakness and Countermeasure |
|---|---|---|---|
| The PM agent | Host platform | PM. Mission decomposition, schedule, state files, reporting to the principal, final integration | If it also does the making, review gets lax. Making goes to the maker model, verification to the verification gate |
| The maker model | Vendor A | Making. Resumes, interview notes, long analytical documents | Can attach plausible numbers that are not in the sources. Caught by the claim ledger |
| The explorer model | Vendor B | Exploration. Broad search, alternative candidates, different perspectives | Can stop at confirming search snippets. Direct reading of primary sources is enforced |
| The local executor | Local runtime | On-the-ground execution. Work that needs the principal's computer and local sessions, job-search cycle logs | Logs can diverge from the actual state. Re-confirmed against the official posting |
| The verification gate | Verification role | Claim-level review. Independent verification, separated from the maker | If it only assigns scores, the pass bar wobbles. The claim ledger is the standard |

Existing skill assets are reassigned by role rather than built from scratch.

- Scout: job-search-curator, alumni-network-scout
- Gatekeeper: career-strategist (Function-Axis judgment and hard gaps)
- Resume owner: jd-resume-tailor, jd-pipeline-orchestrator
- Interview coach: spoken_panel_prep
- Outreach owner: professional-network-inbox-triage, professional-network-cold-dm

## 4. Mission Tiers

Putting the whole team on every mission burns cost and quota first and slows down posting judgments. Missions are divided into tiers.

- **Tier A (full-team deliberation):** Position judgments where a final application decision is at stake, final resumes, final interview notes. Goes through everything, from independent drafts to the rebuttal round and the claim ledger.
- **Tier B (maker and verifier):** Posting-candidate judgments, outreach drafts, company research. Finished with one maker and verification-gate review.
- **Tier C (solo execution):** Posting collection, state-file updates, schedule checks. Executed without deliberation; only the result is recorded.

The PM sets the tier when opening a mission, and the principal can raise or lower it.

## 5. Deliberation Protocol

The purpose of deliberation is not to decide the right answer by vote. It is for teammates with different failure modes to catch one another's blind spots.

1. **Independent drafts first.** Each member submits before seeing the others' answers, to prevent anchoring on the first answer seen.
2. **Rebuttal round.** Each member points out the single weakest point in the other's claims and one missing alternative. Praise and agreement are prohibited. Without rebuttal, it is not deliberation but a chorus.
3. **Claim-ledger gate.** Core claims are broken into units, linked to sources, and classified as confirmed, partially confirmed, or unresolved. Scores are a secondary indicator. If a core claim is unresolved, it does not pass regardless of the score.
4. **Voting is only for preference decisions.** A vote may be used for choices such as which position to apply to first, but not for factual judgments such as whether a posting is actually open. Facts are confirmed against the official posting.
5. **Rounds fixed at two.** After two rounds, the PM decides and escalates to the principal. Rebuttals that are not adopted are recorded with the reason.

## 6. Workflows

### 6.1 Discovery

- Treat the official careers page as the primary source. Do not claim a posting is live based only on aggregator or board information.
- Attach a freshness stamp to each candidate. Re-confirm before the principal acts.
- Do not re-recommend dropped positions or positions already applied to. The state file is the basis for this judgment.

### 6.2 Judgment

- Pass the role through the Function-Axis gate first.
- Record fit, hard gaps, location, and compensation, and assign a star rating. Do not hide hard gaps. If there is a knockout condition, state it as is.
- Report in HTML, in a vertical card layout that fits a phone screen. Do not use tables that require horizontal scrolling. Always include an active link to the official posting.

### 6.3 Resumes

- Classify the JD on the deals, hybrid, or finance-operations axis, then build a tailored resume.
- Read the sample resume and deal sheet directly every time and ground the writing in their contents. Do not invent experience that does not exist.
- The final version goes through Tier A deliberation and the claim ledger. Submission is done by the principal personally in the professional-network platform's app.

### 6.4 Interview Preparation

- Answers are direct, cover only what the principal personally did, go deep on one example, and convert it into dollars. Do not list several examples.
- Spoken answers run about 40 seconds, in easy words, with keywords that match the answer.
- Mark simulation numbers as simulations. Do not make the principal present unverified numbers as personal experience.

### 6.5 Outreach

- Sort professional-network-platform inbounds by type and prepare reply drafts.
- Sending messages, connection requests, and application submissions are prohibited before the principal's explicit approval. Having drafted something is not the same as having permission to send it.
- Job-search mail uses only the designated personal mailbox, for both sending and receiving. Company mail is not used. Confirm the sender and recipient before sending.

## 7. State Files and Repository Structure

The backbone is a code-agent harness. Rules and red lines go in the agent-instructions file, subagent definitions and hooks are managed as files, and changes are kept under version control. A document workspace is used as the channel for document production and scheduled execution. Skills are not automatically shared between the two structures, so the original lives in one place only and the other side is managed as a copy.

```text
job-team/
  AGENT-INSTRUCTIONS.md  team rules, job-search criteria, red lines
  agents/                subagent definitions by teammate
  skills/                skill originals (kept in one place only)
  state/
    pipeline.md          status by position (candidate, under review, applied, dropped)
    seen.md              postings already seen and the do-not-re-recommend list
    decisions.md         record of the principal's decisions and reasons
    claim-ledgers/       claim ledger per deliverable
  reports/               judgment-report HTML
  resumes/               tailored resumes by JD
  interview/             interview notes
```

- The state files are the team's memory. Even when sessions change, reading pipeline.md and seen.md should be enough to continue the work.
- Do not delete dropped and already-applied records. They are the basis for preventing re-recommendation.
- Repositories containing personal material are kept private. Only skills with anonymization and English-language rules applied go to a public repository.

## 8. GitHub Skill Adoption Pipeline

Adopt newly released useful skills quickly and easily, but put gates in place so that fast adoption does not become a fast incident.

1. **Discovery.** Each day, shortlist candidates from GitHub trending and short-form video, and open the original repo directly to check stars, recent commits, and license. Do not trust the pitch copy alone.
2. **Code review.** It must pass the verification gate's code-only first gate. Build a complete file inventory, check for execution, network access, file deletion, and credential access, and pinpoint findings by file name and line number. Selective review that looks at only part of it is prohibited.
3. **Trial.** Attach it to one owner first and test it on one real mission. Leave the result on record.
4. **Adoption.** If it passes, commit it to the team repository and update the list of which skill is attached to which teammate. If it fails, record the reason and discard it.
5. **Version control.** Agent definitions, skills, and rule changes are left in commit units. A bad change must be revertible. The skill original lives in one place only, and copies leave a synchronization record.

Installing an external code-review tool itself is a separate decision. It requires model-provider and API-key setup and code may leave the machine, so before installing, confirm the provider and the scope of what gets transmitted with the principal.

## 9. Red Lines

- Application submission, professional-network-platform message sending, connection requests, and profile changes are prohibited before the principal's explicit approval.
- Do not use company mail for job-search mail. Both sending and receiving use the designated personal mailbox.
- Do not re-recommend dropped positions or already-applied positions.
- Do not claim a posting is live based only on aggregator information.
- Do not put nonexistent experience, nonexistent numbers, or unverified claims into deliverables.
- Do not mix job-search material into the work-team repository or company-side channels.
- Do not drag deliberation rounds beyond two.

## 10. Success Metrics

- Interview conversion: the share of recommended positions that actually lead to an interview
- Judgment accuracy: the lower the share rejected for a hard gap after recommendation, the better
- Freshness: the number of cases where the report-time state diverged from the posting's actual state
- Re-recommendation violations: the number of dropped or already-applied positions re-recommended. The target is 0
- Deliverable quality: the share that pass with zero unresolved core claims in the claim ledger
- Principal decision speed: the time from receiving a report to deciding. Long, blurry reports make this metric worse

## 11. Risks and Countermeasures

- **Cost and quota.** Full-team deliberation is expensive. Divide by mission tier and run only the important ones at Tier A.
- **Material boundaries.** Job-search material spreads across several vendors' agents. Divide material into tiers and give sensitive material only to teammates who need it.
- **Endless deliberation loops.** Fix rounds at two, after which the PM decides.
- **Duplicate reporting.** The PM agent's standing watch and team reports can overlap. Divide roles: watching belongs to the PM agent, making and judgment belong to the team.
- **State files diverging from reality.** The local executor's logs or the state files can differ from a posting's actual state. Re-confirm against the official posting before the principal acts.

## 12. Phased Build Plan

- **Week 1 pilot.** Create the repository structure and the agent-instructions file, and run one posting-judgment cycle with just the scout and gatekeeper roles. Check whether the deliberation protocol actually catches blind spots.
- **Week 2 expansion.** Attach the resume owner and interview coach, and apply Tier A deliberation to one real position.
- **Week 3 automation.** Activate the GitHub skill adoption pipeline and attach scheduled discovery through the document workspace's scheduled execution.
- **Week 4 review.** Evaluate the pilot results against the success metrics and adjust team composition and tier criteria. Align the common foundation with the work-team design.

At the end of each phase, report the results to the principal and confirm whether to proceed to the next phase. If deliberation does not lead to quality improvement in the pilot, adjust toward reducing the number of teammates.

## 13. Structural Improvements Adopted (approved by the principal, 2026-12-25)

The current structure is fine as a starting point but is not the best. There are three weak points. If the PM handles coordination, selection, and reporting all at once, it becomes a bottleneck with no mechanism to check the PM's judgment. If the verifier is fixed, that blind spot becomes the whole team's blind spot. Teammates differ in reliability, so treating them with equal weight lets a weak teammate's errors pass through as is. The four items below are folded into the structure.

### 13.1 Core Three Plus On-Call Specialists

- The standing core is reduced to three: the PM (the PM agent), making (the maker model), and verification (rotating owner).
- Exploration (the explorer model) and local execution (the local executor) are called in only for Tier A missions. Tier B and C finish with the core alone.
- Reason: full-team deployment burns cost and quota first and slows posting judgments. In a job search, speed is competitiveness.

### 13.2 Verifier Rotation

- The verification owner rotates every mission. An agent from a different vendor than the maker reviews the work.
- Resumes and interview notes made by the maker model are not reviewed by the same model family. The PM agent or the explorer model takes the claim ledger.
- The verification gate is kept as a role name, but the owner is not fixed. The maker and verifier are recorded together in the mission record.

### 13.3 PM Check Mechanism

- When the PM selects a candidate, the selection rationale is recorded in the state file.
- The runner-up candidate is always reported alongside, so the principal can choose differently from the PM's selection.
- Drop judgments are not finalized by the PM alone. The drop reason is recorded and included in the report to the principal.

### 13.4 Reliability Weighting

- Each teammate's unresolved and partially confirmed claim-ledger counts are accumulated in the mission records.
- Assignments are based on the reliability record. Exploration results that did not open primary sources are not used as a basis for judgment, only for candidate discovery.
- The local executor's logs are treated as reference material only until re-confirmed against the official posting.
