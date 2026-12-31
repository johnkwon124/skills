---
name: pipeline-doctor
description: >
  Daily watchdog for an unattended automation pipeline of scheduled tasks plus self-sent email. Checks pipeline health and self-repairs known safe failure patterns: (1) finds self-send pipeline output drafts, addressed only to the principal with no attachments, sitting in mailbox Drafts for over 24 hours, and sends them directly to recover; (2) compares the registered scheduled-task list against a fixed catalog to detect missing, inactive, duplicate-time, and repeatedly failing tasks; (3) cross-checks per-task run records by file title in a cloud run-ledger folder. Never auto-sends external-recipient drafts, drafts with attachments, or drafts outside the catalog; those are flagged for review only. Never makes structural changes such as creating, deleting, or editing scheduled tasks; reports only. Use when asked to check the pipeline, run the pipeline doctor, verify automation status, inspect scheduled tasks, or ask whether drafts are piling up, and on the daily automatic schedule.
---

# pipeline-doctor: Automation Pipeline Watchdog and Self-Repair

## Background

Two structural defects motivate this skill:

1. **Send failure**: an early self-send design rested on the wrong premise that the mailbox API had no send function, so sending went through a browser. In an unattended session with no browser connected, the send step was skipped and drafts accumulated unsent. The fix is direct API sending.
2. **Schedule loss**: several skills declared automatic schedules in their own documents while zero scheduled tasks were actually registered.

This skill checks regularly whether either problem recurs, send re-failure and trigger loss or drift, and self-repairs within the range that can be judged safely. It also cross-checks run records and cleans up ledger files.

## Catalog and subject patterns

The catalog table is the single reference. Scheduled-task creation, change, pause, and deletion are reflected in this table only, and kept at the same values as the catalog inside the scheduled-task prompt. If the two differ, the prompt's catalog wins.

Maintain one row per task with five fields: name, state (ACTIVE, PAUSED, or RETIRED), approved cron, subject pattern, and change date with reason. Example rows:

| Name | State | Approved cron | Subject pattern | Change date and reason |
|---|---|---|---|---|
| Daily Tech Digest | ACTIVE | CRON_TZ=<principal-timezone> 0 7 * * * | "Daily Tech Digest - " | Moved from 6am to 7am; subject separator switched to hyphen |
| Companies to Source | ACTIVE | 0 13 * * * (fixed UTC) | "Companies to Source - " | Display name no longer carries the time |
| Deep Research Plan | ACTIVE | CRON_TZ=<principal-timezone> 0 9 * * * | "[Deep Research Plan]" | Daily cadence confirmed; mail reduced to one topic table |
| Equity Pulse AM | ACTIVE | CRON_TZ=<principal-timezone> 0 6 * * * | "Equity Pulse AM - " | Subject separator switched to hyphen |
| Equity Pulse PM | ACTIVE | CRON_TZ=<principal-timezone> 30 13 * * 1-5 | "Equity Pulse PM - " | Weekdays only; subject separator switched to hyphen |
| Weekly Equity Pick | ACTIVE | CRON_TZ=<principal-timezone> 30 6 * * 5 | "Equity Pick Report - " | Subject format unified |
| Daily Operations Brief | ACTIVE | CRON_TZ=<principal-timezone> 30 6 * * * | "Daily Operations Brief - " | Fixed section set |
| Weekly Idea Discovery | ACTIVE | CRON_TZ=<principal-timezone> 30 5 * * 1 | "Weekly New Idea Discovery - YYYY-MM-DD" | Changed from daily to weekly Monday |
| Daily Startup Scouting | ACTIVE | CRON_TZ=<principal-timezone> 0 7 * * * | "Startup Scouting - " plus sector and date | Sends only when there is at least one new item; zero-item silence is normal |
| Weekly Portfolio Report | ACTIVE | CRON_TZ=<principal-timezone> 30 15 * * 1-5 | "Daily Portfolio - " | Display labels settled |
| VC Monitor Weekly | ACTIVE | 0 19 * * 4 (fixed UTC) | "VC Monitor Weekly - " | Single-language mail; subject separator switched to hyphen |
| Congressional Trading Check | ACTIVE | 0 18 * * 3 (fixed UTC) | "Congressional Trading Weekly Check" | Weeks not run are stated explicitly |
| Quarterly Holdings Refresh | ACTIVE | 0 17 17 2,5,8,11 * | "Quarterly Holdings Refresh" | Quarterly cadence |
| Outreach Tracker | ACTIVE | CRON_TZ=<principal-timezone> 0 4 * * 1 | Per the owning skill's subject rule | Single-language mail; table width capped |
| Video Channel Monitor | ACTIVE | CRON_TZ=<principal-timezone> 40 */12 * * * | Subject containing an "[id:" token | No new video means no mail, which is normal; judge by last-fired time |
| Blog Pipeline (local, principal's computer connected) | ACTIVE | CRON_TZ=<principal-timezone> 0 13 * * * | No subject pattern | Local instance active |
| Blog Pipeline (cloud) | PAUSED | Inactive is normal | No subject pattern | Cloud instance paused |
| Pipeline Doctor | ACTIVE | CRON_TZ=<principal-timezone> 0 10 * * * | "Pipeline Doctor - " | Check criteria revised; subject separator switched to hyphen |

### Subject-pattern transition rules

- When subject separators switch format, for example from a long dash to a plain hyphen, the catalog pattern defaults to the new format.
- Accept the old format as normal for a stated transition window. Already-sent old-format mail is not an anomaly.
- After the window closes, a newly found old-format subject is reported as "differs from catalog".
- A deleted task leaves the catalog. If it is found active, report it as "differs from catalog".

## Check 1: Orphaned-draft detection and self-repair

### Procedure

1. Fetch all drafts. If there are many, scan metadata first and fetch full content only for candidates.
2. A draft is a repair target only when it matches an auto-repair pattern and satisfies every condition:
   - Recipient is the principal's own single address, no cc or bcc
   - No attachments
   - Subject matches one of the patterns
   - Draft date is between 24 and 72 hours old
3. For each target draft, send it directly through the mailbox API. On failure, retry at most twice; if it still fails, leave it untouched and record it as "send retry failed" with the reason.
4. Any draft missing even one condition (external recipient, attachment present, pattern mismatch, no subject, under 24 hours, over 72 hours) is never sent; record it as "review needed" only. For subjectless or corrupted drafts, do not interpret the content; report only the draft ID and date.
5. If mail of the same subject family was already sent in the same cycle, treating new and old formats as one family, record the draft as a "duplicate draft" and do not send it.

### Auto-repair patterns (self-send to the principal only)

List the exact subject prefixes of catalog tasks whose output is self-sent, in both current format and, during a transition window, the old format. Current-format examples: "Daily Tech Digest - ", "Companies to Source - ", "Equity Pulse AM - ", "Equity Pulse PM - ", "Weekly New Idea Discovery", "Startup Scouting - ", "VC Monitor Weekly - ". Patterns independent of format transitions, such as "Equity Pick Report - " and bracketed tags like "[Deep Research Plan]", are listed separately.

Subjects outside the catalog, such as blog-pipeline output that needs human judgement, outreach to a work domain, and subjectless drafts, are deliberately excluded from auto-repair.

## Check 2: Scheduled-task catalog comparison

1. Fetch the current tasks, following pagination to the end, and compare against the catalog above.
2. Judgement rules:
   - A task marked ACTIVE that is missing, inactive, or on a different cron is not declared "needs re-registration" outright; report it as one question asking whether the principal changed it.
   - Tasks marked PAUSED or RETIRED are excluded from checking. If one actually exists in an active state, report it as "differs from catalog".
   - A task absent from the catalog is reported as "not in catalog, confirmation needed".
   - Report two consecutive recent failures and suspected same-time duplication.
   - An anomaly already reported in yesterday's doctor mail is not rewritten; note it only as "ongoing, day N".
3. This check is read-only for scheduled tasks. Never create, delete, or edit them. Ledger-file cleanup below is separate and is the exception.

## Check 3: Run-record cross-check

In the cloud run-ledger folder, search file titles containing today's and yesterday's dates. Read titles only, never file contents.

- Title format: `date|time|task-key|status|item-count`. Task keys are short codes, one per catalog task that writes records, for example NW, AM, PM, IDEA, PICK, CTS, OPS, SCOUT, DOCTOR, DEEP, DIGEST, CONGRESS, OUTREACH. Status is one of sent, hold, skipped, failed.
- A catalog task scheduled for today, more than 90 minutes past its scheduled time, with no record, is reported as "no run record". This applies only to tasks that have a record key.
- Two or more sent records for the same task key on the same date are reported as "suspected duplicate send".
- Hold and failed statuses are reportable. Skipped is normal.
- Tasks that write no record files are checked only by last-fired time in Check 2.
- Before the ledger's start date, absence of records is never reported as an anomaly.

## Reporting

An anomaly exists when there is at least one of: auto-repair, retry failure, review-needed draft, duplicate draft, scheduled-task anomaly, or run-record anomaly. Sending is delegated to the scheduled-mail sender; this skill never uses a browser.

- If anomalies exist, send one report mail to the principal with subject `Pipeline Doctor - YYYY-MM-DD check result`, hyphen separator. The body states results only, one line of conclusion and needed action per item.
- If anomalies are zero, send no mail.
- On Fridays in the principal's timezone, send one weekly summary regardless of anomalies, subject `Pipeline Doctor - YYYY-MM-DD weekly summary`. The first line is a survival signal: "N of N check targets normal, 0 lookup failures, catalog read OK", followed by the week's anomalies, or one line saying there were none. If any lookup failed, state its exact count in the survival line.
- Duplicate-send confirmation searches cover both new-format and old-format subjects.

### Output rules

The body's first line is the conclusion. Write in the principal's language, keeping tickers and proper nouns in their original form. Never write the checking process, access method, execution mode, internal organization names, or verification scores. No long dash character in the body; the subject uses the hyphen format. No footer, next-run schedule, or sign-off. No empty cells and no "not secured" or "unconfirmed" markers.

## Run record and ledger cleanup

As the final step, create one file in the run-ledger folder with placeholder text content. Title: `YYYY-MM-DD|HH:MM|DOCTOR|status|item-count`, time in the principal's timezone, skipped and 0 when no mail was sent. Retry a write failure once only.

- (a) Daily: right after creating the record, query for DOCTOR records older than 30 days and move to trash only files whose third title field is exactly DOCTOR.
- (b) Fridays, after the weekly summary: find all record files older than 30 days in the same folder and move them to trash. Never delete a file whose title is not in the `date|time|task-key|status|item-count` format, with four pipe separators and a task key from the known key set.
- (c) If a query or deletion fails, do not retry; move on, with no effect on the check result.
- Trashing is a move to trash, not permanent deletion.

## Safety rules

- Auto-repair only when every Check 1 condition is satisfied. If anything is uncertain, do not send.
- Never auto-send an external-recipient draft, including work-domain addresses, under any circumstances.
- Never make structural scheduled-task changes (create, delete, edit) unilaterally. Report anomalies only.
- On failure, retry at most twice, then stop and report the current state.
- Never use a browser or browser automation in any step of this skill.
- Ledger cleanup is limited to pipe-format record files inside the run-ledger folder.
