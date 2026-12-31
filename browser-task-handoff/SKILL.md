---
name: browser-task-handoff
description: >
  Opens the principal's own machine browser to perform online work on their behalf: filling online application forms and updating records that need the principal's logged-in session and personal browser. When an input package arrives (URL, field values, attachment file reference, fields to leave blank), the agent opens the browser, fills every field, and stops just before the final screen. Consent checkboxes, signatures, and Submit buttons always remain the principal's own action. Use when asked to fill an online application, update a record in a system that needs the personal browser session, or open the principal's own browser to do the work, and when a cloud browser is blocked or the personal session is required. Do not use for public information lookup that needs no login, for document work that is not browser operation, or for work that must complete submission unattended, since this skill never submits.
---

# browser-task-handoff

## Purpose

Open the principal's own machine browser to perform online work: form entry and record updates. Do the work that needs the principal's session and personal browser, but never perform consent, signature, or submission on their behalf.

## Stack

- **Primary engine**: browser automation against the principal's own browser
- **Backup**: computer-use, when browser automation fails
- **Environment**: the browser on whichever of the principal's machines the agent is running with

## Browser auto-selection (mandatory, before any browser automation)

The principal may use more than one machine. Always use the browser on the local machine the agent is running with.

**Sequence**:
1. List connected browsers.
2. If one is marked local, select it.
3. If there is no local marker, or two or more browsers are connected, show the list (name, OS, device ID) and get the principal's selection before selecting. Never infer the browser from the file-saving device bridge's OS; the bridge and the chosen browser can be different machines. For unattended runs, use the last selected browser and state that fact in the report.
4. If no browser is connected at all, ask the principal to open the browser extension and press Connect, then wait.

Skipping this step can open the wrong machine's browser, so it always runs first.

## Pre-flight checks (mandatory)

1. Run browser auto-selection above.
2. Check the target site's login state first. If logged out, ask the principal to log in, then stop. Never report "login is probably needed" by estimation; check first, then speak.
3. Confirm the machine is awake. If it is asleep, ask the principal to wake it.

## Absolute rules

1. **Never press Submit, final-save, or confirmation buttons.** For record systems, saving a draft record is allowed; anything in the Submit family is prohibited. For applications, fill up to just before the final screen.
2. **Never touch consent checkboxes or legal signature fields.** The principal checks and signs personally.
3. **Never bypass a captcha, identity check, or MFA.** Leave the screen open and report to the principal.
4. **Never fill fields the input package marks as leave-blank or principal's-own.**
5. If a file upload fails with a site error, retry; if it still fails, report. Bypass techniques such as script injection only with the principal's approval.
6. If an unexpected screen appears mid-task (extra step, new consent form, payment request), stop and report.

## Mode A: Online application entry

### Input
Use the input package as delivered. It contains:
- Application page URL
- Field-by-field values, including leave-blank and principal's-own designations
- Resume file location and the filename to submit under

### Sequence
1. Browser auto-selection plus pre-flight checks.
2. Open the application link.
3. Check whether login is required. If an account is needed, report and wait for account-creation instructions.
4. **Before entering anything, scan every field to the end**, across all steps of a multi-step form. Identify captchas, consent checkboxes, re-application limits, and location requirements at this stage and include them in the report.
5. Derive answers from the resume, and from a supporting profile document if one exists. Fill values missing from the package from the resume. Never invent.
6. **Fill every field, including optional ones.** Leave only the items the package designates as blank. No gaps left casually.
7. Attach the resume as PDF. The submitted filename carries no version markers such as v2, r3, or DRAFT.
8. Stop just before the final screen and leave the tab open.

### Completion report format
- Steps and fields entered
- Items left blank, with reasons
- Notable findings from the scan stage: captcha, consent forms, restrictions
- Final screen state and what the principal must do: checkboxes, signature, Submit

## Mode B: Record-system updates

- Follow the record system's own update procedure; this skill contributes browser selection and the absolute rules only.
- **Save only; never press anything in the Submit family.**
- The coordinating agent passes only the company name and a "register it with the skill" level instruction, and issues no separate directives of its own in between.
- Never access the record system from a cloud browser when it has a history of security blocking, SSO, or MFA requirements; use the personal session.

## Reporting principles

- When blocked, report the current state instead of improvising a workaround.
- Write completion reports from values actually entered, and clearly separate any field filled by estimation.
