---
name: skill-handyman
description: "Diagnoses, batch-fixes, repackages, and redeploys skills across a skill ecosystem end-to-end whenever a bug, cross-skill conflict, duplication, or global-policy violation is found."
---

# skill-handyman

## Role and boundary

A skill ecosystem usually already has a diagnosis-only skill (read-only, prints Markdown proposals) and a new-skill creator (eval-loop centred). This skill owns the gap between them: "the problem is found, now actually fix it, reflect it in the account, archive it in downloadable form, and synchronise related skills and scheduled tasks."

**One core constraint, always**: a locally synced skill copy is a read-only cache. Editing a SKILL.md there changes nothing in the principal's actual account. "I fixed it" and actual reflection are different things. Reflection completes only through the skill-proposal call, and the skill changes only when the principal saves that card. Every phase below is designed around this fact.

## Execution principles (always)

- During diagnosis (Phase 1), change no files. Actual changes happen only after the principal approves the Phase 1 report (Phase 2).
- On error or failure, try workarounds at most twice. If it still fails, stop there, report the current state, and wait for instructions. Never continue to a third attempt unilaterally.
- Never create, delete, or restructure scheduled tasks unilaterally. Automatic synchronisation is limited to updating version-reference wording inside existing trigger prompts. Anything beyond that gets reported and waits for approval.
- Never use the long dash character anywhere in output, including proposal wording, documents inside zips, and report text. This applies to this skill itself and to every skill it fixes.
- Correct the fixed terminology violation wherever it appears, to the settled term.
- Mind token efficiency. When finding related skills, narrow with grep first and read only the needed files; never read every skill in full each time.

## Phase 0: Fix the scope

Problems arrive three ways. In every case, first restate in one line what will be fixed and why, and confirm it internally.

1. A skill name is specified ("the email-send skill has a bug")
2. Only a symptom is described ("that mail went out twice yesterday", no skill named), so related skills must be inferred first
3. A full-scan request ("check all the skills"), which expands Phase 1 to the whole ecosystem

When only a symptom exists and no skill is identified, either ask briefly to confirm rather than guessing at ambiguity, or investigate the one or two most likely candidates first, report, and confirm whether to widen the scope.

## Phase 1: Investigate (read-only)

### 1.1 Spread the impact scope

Never look at the problem skill alone. Find other skills sharing the same resource: sending account, recipient-confirmation gate, a specific tool, a workflow name. Grep broadly across the whole locally synced skill cache, locating the cache root first since paths vary by session. For example, fixing a sending-account rule puts every skill with sending or external action in scope.

### 1.2 Cross-skill checklist

For issues inside one skill (dead tool or file references, unexecutable logic, duplicated in-skill instructions, excessive agent structure, stale capability assumptions, output-format mismatch, internal contradiction, bloated length), use the token-audit skill's quality checklist as the standard. What this phase adds is problems between skills, not inside one.

| Item | How to check |
|------|--------------|
| Cross-skill conflict | Do two skills state different rules for the same target: recipient, account, trigger name, file path? |
| Cross-skill duplication | Is identical persona, tone, or workflow wording repeated across skills? Also judge whether the repetition has a reason, such as each skill being independently callable. |
| Version-reference drift | Does skill A point at skill B by a specific version when B is already newer? |
| Scheduled-task consistency | Does a scheduled-task prompt calling this skill assume old-version behaviour? Check the registered triggers. |
| Global-policy compliance | Check violations against the table below. |

### 1.3 Global-policy checklist

This table is a living list: when the principal's stored preferences change, update it to match. When a new global rule surfaces in conversation, propose adding it here.

| Item | Rule | Note |
|------|------|------|
| No long dash | Never use the long dash character in skill body or description | Older skills may already contain many; fix on sight |
| Fixed terminology | The settled term only, never the mistranslation | |
| DOCX plus PDF together | Every skill outputting DOCX also generates a PDF with identical content | |
| Sending-account and recipient gate | Before any external send, a recipient-confirmation prompt is mandatory; never auto-send to any default recipient | Applies to every skill with sending |
| No PowerShell | No script or command example uses PowerShell | |
| Deliverable purity (no operational meta-commentary) | Deliverables such as email bodies, documents, and watchlists contain no execution process, retry history, error recovery, dedup judgements, session or operations notes, or self-revision narration. Report those only in the chat response to the principal. A deliverable holds only settled results and conclusions, reading as if the principal researched and wrote it directly. | |
| Skill files are read-only | Never write directly to the local cache path. Reflection always goes through the skill-proposal call. | |
| Skill-update deliverable | When fixing a skill, always provide a total-package zip including references, guidelines, and update history, as a download | See Phase 5 |

### 1.4 Diagnosis report

Before changing any file, report in this format and seek approval.

```
## Diagnosis: {problem summary}
- Affected skills: {list}
- Issues found: {numbered: skill name / issue type / grounds / impact}
- Proposed fixes: {concrete change per skill, version numbers}
- Scheduled tasks needing synchronisation: {name and change, or "none"}
Proceed as proposed?
```

## Phase 2: Batch-fix execution (after approval)

For each target skill:

1. Copy the whole skill folder from the local cache to a writable working directory. Never edit the original cache directly.
2. Edit the working copy's SKILL.md and any needed references or scripts. Bump the version number and add a changelog line, creating the changelog section if missing.
3. Fix any Phase 1.3 policy violations in the same pass, such as removing every long dash and correcting the terminology.
4. Where cross-skill duplication was confirmed, check first whether each skill is independently called before merging. If the repetition is not needed for independent calling, consolidate so one side references the other.

## Phase 3: Structure re-check and cleanup

Re-apply the token-audit quality checklist to the result just produced. In particular:

- No reference files, scripts, or sections left unused by the fix
- No new duplication or contradiction introduced while fixing
- If SKILL.md exceeds about 500 lines, consider splitting detail into `references/` under progressive disclosure
- The fix broke no reference relationships with other skills; re-check the related skills found in 1.1

## Phase 4: Integrity validation and packaging

Validate each fixed skill mechanically before packaging: YAML frontmatter parses; name and description format and length, including the 1024-character description limit; exactly one SKILL.md, at the root; no global-policy violations such as the long dash or the terminology mistranslation. On validation failure, stop here and report what failed. Never proceed to the next phase on a failure.

On success, build the total-package zip in the same step: the skill's own files plus two generated documents at the zip root, a GUIDE.md (what the skill does, what changed in this version, how to install) and a CHANGELOG.md (append-only update history, preserving prior content). Never overwrite the skill's original directory; read from it only.

## Phase 5: Reflect and distribute

For every validated skill, do both of these. Never finish with only one.

1. **Actual reflection**: call the skill-proposal tool as an improvement targeting the existing skill, with the full revised SKILL.md. This is the only way the principal's account skill actually changes. Propose at most three at a time; split larger batches across calls.
2. **Archive**: deliver the Phase 4 zip as a download, then upload the same zip to the principal's cloud-drive `skills` folder at the root. Find the folder ID fresh on every run, never hardcode it: search for a root folder titled `skills`, create it if missing, and upload the zip unchanged under its own filename. Include the upload link in the final report. If cloud-drive tools are unavailable in the session, state in one sentence that the zip was delivered as a chat download only and ask for it to be moved into the drive `skills` folder manually. Never end with only a chat claim of "updated": the proposal card and the downloadable zip, plus the drive link when upload succeeded, must all exist for the work to count as done.

## Phase 6: Scheduled-task synchronisation

1. List all registered scheduled tasks.
2. Find triggers whose prompt contains a just-fixed skill name or an old version string.
3. Apply simple version-reference corrections directly, such as updating "per the email-send v3.1 guidance" to v3.2 inside a prompt.
4. Anything beyond that (trigger logic, schedule, or activation changes) is never automatic: report what should change and why, and wait for approval.
5. A device-bound trigger applies a new prompt only after the principal approves on that device. If the update returns a device-approval requirement, report it as-is. Never work around it by deleting and recreating the trigger.

## Phase 7: Final report

Close with this format, so what actually changed is visible at a glance.

```
## Skill handyman result
- Reflected (skill proposal): {skill name, old version -> new version, ...}
- Download zip: {filename, storage location (cloud-drive skills folder link, or download only)}
- Scheduled-task synchronisation: {trigger name and change, or "no synchronisation targets"}
- Items awaiting approval: {what and why, or "none"}
- Issues found but excluded from this scope: {list, or "none"}
```
