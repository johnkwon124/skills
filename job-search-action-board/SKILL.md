---
name: job-search-action-board
description: >
  Unattended evening job-search pipeline run. Collects and evaluates the day's
  positions through a curator skill (function-axis gate, diversity cap,
  repeat-exposure fatigue, weekday channel schedule, daily direct search of
  large technology employers, recommendation-eligibility criteria), maps
  alumni referrals only for positions that pass eligibility (at most 15,
  1-3 contacts per position, closest to the hiring team), saves an action
  board, and self-sends it by email with no approval gate. External actions
  (applications, direct messages, alumni contact) are prohibited.
---

# job-search-action-board: Unattended Job-Search Pipeline

This is the principal's unattended evening collection run. It executes Phases A-C of the job pipeline only. It never takes external action: no applications, no direct messages, no alumni contact. The one exception is the action board and failure-alert email sent to the principal's own address, which goes out automatically with no approval gate because self-sending is not an external action.

## Step 0: Local state lock (before everything)

Read the state file in the working folder. If missing, create it:

```json
{
  "last_sent_date": null,
  "last_success_date": null,
  "phase_b_history": [],
  "pending_alumni_lookup": []
}
```

- If `last_sent_date` equals today's date, exit immediately. Report that today's board was already sent and the local lock prevented a duplicate, and send no email.
- The alumni cache accumulates per company and is never overwritten wholesale; always upsert by company key.

## No-catchup rule (all phases)

This run collects and evaluates only today's positions and data. Even if the previous run failed or several days were skipped, never backfill past dates or bundle several days into one send. Missed dates are simply passed over.

## Execution phases

1. **Phase A**: collect and evaluate the day's radar positions with the job-search curator skill. Follow the curator's channel-schedule judgement exactly: on full-channel days it runs every channel (mail alerts, applicant-tracking systems, job boards, web search, frontier-lab direct crawl, large-employer direct search, unknown-company discovery); on light days only mail alerts and a reduced web search. Direct search of large technology employers runs every day regardless of the full/light judgement. The orchestrator never second-guesses this decision; the curator already decided by weekday, including that exception. The curator returns a radar with the diversity cap (at most 3 slots per company in the top N, default 15) and repeat-exposure fatigue (a role family exposed undecided in 3 or more of the last 5 runs is auto-excluded) already applied; trust and use that output as-is, and never reimplement the diversity logic. Personalised recommendation feeds that need a live browser stay off by default in unattended runs.

2. **Phase B**: run alumni mapping only for positions that pass the curator's recommendation-eligibility criteria. Positions screened out, or concluded by the curator as reference-only or mismatch, are never targets of this phase: referrals are a consumable asset and are not spent on seats that will not be recommended. Finance-operations-classified positions are excluded the same way. Eligible positions number at most 15, and may be fewer; never pad the list to fill it. Pass each position's role and team as the target job description and map 1-3 alumni closest to the hiring team, meaning people who can actually refer into that position, not merely alumni somewhere at the company. Use the principal's configured schools as the alumni basis. Per company, in order:
   1. **Live search first**: if live professional-network access fails immediately, wait 30 seconds and retry exactly once. On success, write results to the action board and upsert that company's entry in the alumni cache, refreshing its last-confirmed date.
   2. **Cache on live failure**: look the company up in the alumni cache. If present, use the cached data and label each contact with its last-confirmed date; never hide freshness. If absent, mark the referral as pending, never invent a person, and add the company to `pending_alumni_lookup` in the state file, without duplicates.
   3. Append the per-company outcome counts (live success, cache used, fully pending) to `phase_b_history` in the state file, keeping only the most recent 7 entries. These values live in the state file only, never in the email body.
   - **Completion guarantee**: companies left in `pending_alumni_lookup` are picked up and finished by the next interactive session's Phase D. When the principal's computer is off or the browser login has expired, cache and pending absorb the failure by design. To keep the cache thick, periodically pre-run alumni mapping over an expanded company list in interactive sessions.
   - Roles the curator already excluded by repeat-exposure fatigue never enter the top-15 candidates, so Phase B does not filter them again.

3. **Phase C**: save the results as one action board markdown file in the working folder, named `action_board_YYYY-MM-DD.md`. Curator outputs such as channel mode, diversity cap state, and fatigue counts are recorded only at the top of this file, for audit and debugging, never in the email body: the email carries results only, no methodology or process narration.

   The decision-request table must include these columns: rank, company and role, location, compensation, score, screening, referral (1-3 people), job-description link, recommendation. Referral contacts carry name and title, with profile and job links as clickable raw URLs; no referral is shown as a dash. The table holds every position that passed eligibility, at most 15 and possibly fewer, in one table, never split into top-5 and full tables. Screened-out and reference-only positions never enter this table; they move to a short reference list at the bottom of the email. The recommendation is one of referral-first, parallel, direct-apply, or pass.

Always stop at Phase C. Never pass an approval gate unattended. No applications, messages, or alumni calls.

## Frozen email template (results only)

The email body contains no methodology or process narration: no channel-mode banner, no collection-summary banner, no diversity-cap or fatigue banner, no cache-use explanation banner. That information lives only in the action board file. The email holds only today's eligible positions (at most 15, possibly fewer), each position's alumni contacts (1-3), and detailed evaluations. Positions the curator itself concluded were reference-only or mismatch never mix into the decision table; they go to the reference list.

### Subject: exactly this format, no exceptions

```
Job Search Action Board - YYYY-MM-DD
```

No emoji prefixes, no long-form dates, no suffixes such as version or phase-complete markers. The separator is a plain hyphen; never the long dash character.

### Body skeleton: keep this structure, fill only the data

- Header band: title with date, then one line with today's position count (noting how many are new discoveries, when any) and the top score.
- New-discovery callout, only when newly discovered companies exist.
- Decision-request table: one row per eligible position, columns rank, company and role, location, score, screening badge, referral names or dash (with last-confirmed date when from cache), job link, recommendation. Column order never changes.
- Detailed evaluation cards: one per position with company and role heading, 2-3 sentences of fit grounds, compensation, and 1-3 alumni contacts with name, title, and profile URL, or a pending note when none.
- Reference list, only when below-threshold positions exist: company and role, score, one-line reason, carried over from the curator's eligibility judgement.
- Footer: skill name, date, phases completed, and how to start Phase D in conversation.

Fill only the marked placeholders. Never redesign CSS values, colours, or layout per run. Channel mode, per-source collection counts, diversity-cap state, fatigue logs, and cache banners do not exist in this template; do not add them.

### Send path: absolute rule

Pass the body only as the scheduled-mail sender's HTML body parameter, at mail-protocol level. Never type an HTML string into a webmail compose window through browser automation, under any circumstances. If the sender call fails, do not retry here; go to the fail-loud path.

## Fail-loud guarantee: silence is prohibited

If this run cannot complete at any stage (search fully down, a phase exception, file save failure, sender failure), never exit quietly. Always do one of:

- **Success**: send normally with the frozen template.
- **Partial failure** (for example Phase A done but Phase B fully failed, or some sources down): build the action board from what was secured, send it, and state the failed stage at the top.
- **Total failure**: send a minimal failure alert through the scheduled-mail sender, with subject `Job Search Action Board - Failed - YYYY-MM-DD` and a body naming the failed phase, an error summary, and the last successful send date from the state file.

Either way, exactly one email lands in the inbox every day, so silence itself becomes the anomaly signal.

**State updates only on verified success.** Set `last_sent_date` and `last_success_date` to today only when the sender returns exactly the sent status together with a message ID for that mail, for both success and partial-failure boards. A total-failure alert does not update them, because it reported a failure rather than delivering a board. Never infer success from a narrative summary or from the mere fact that the sender call ended without exception; always check the returned status field. This rule exists because a past run recorded success in the state file for a mail that existed nowhere in sent or drafts.

## Send procedure

### Step 1: Mailbox duplicate check (backup to the Step 0 lock)

Search the mailbox for today's exact subject from the last two days, sent and drafts included. One or more hits: exit immediately. Having passed the local lock, this is mostly a formality.

### Step 2: Delegate sending to the scheduled-mail sender

The sender owns sending, post-send verification, and retries. This run only builds the subject and the frozen-template HTML body and hands them over. Pass the completed HTML string itself as the body value; never put a shell command-substitution expression in a parameter value, because tool calls are not a shell and the literal text would be sent. Never open a browser or press Send directly.

Call the sender with the subject, the HTML body, a dedup query for today's subject in sent mail, and no recipient override, so it self-sends to the principal.

The sender returns a status (sent, skipped as already-sent, failed, or unverified) with a reason and, when present, a message ID. Reflect that return value in the final report as-is. Update the state file's sent and success dates only when the status is exactly sent with a message ID. On skipped, failed, or unverified, never mark the state successful, report the reason as-is, and never open a browser or improvise a retry.

**Success report**: sent subject, channel mode, radar count, top count, referral counts split live, cache, and pending, diversity-cap state, fatigue-excluded count, and pending companies to finish in the next interactive Phase D.

All figures and company information follow the sub-skills' source rules; the orchestrator invents no new facts. If web search fails as unavailable after two retries, build a partial board from collectable sources only. Do not put that fact in the email body; honesty shows through how many positions actually passed eligibility that day, which may be few, and the partial-collection fact is recorded only in the action board file. A partial board is still always sent: not sending and showing fewer are different things.
