---
name: inbox-triage
description: >
  Scans a professional-network inbox for unprocessed new inbound messages, classifies them
  by type (recruiter or job offer, deal or founder inbound, networking, no-action), and
  proposes a response direction with reply drafts. Recruiter and job messages delegate fit
  judgement to a career-strategy skill; other types get direct reply proposals. Approved
  replies hand off to a messaging skill for actual sending. Use for any inbox check or
  response-proposal request: checking messages from yesterday, last night, or today,
  organising the inbox, DM triage, asking what new messages arrived, or processing unread
  messages. When the user explicitly asks only for cold outreach starting a new conversation,
  use the outreach skill directly instead.
---

# inbox-triage: Scan, Classify, Route

Instead of opening every inbound message one by one (recruiter offers, founder contact, networking, promotional messages), this skill extracts only new and unprocessed messages, organises them by type, and proposes response directions.

Core design principle: **this skill holds no judgement or sending logic of its own**.
- Fit judgement for job and recruiter messages (function-axis, screening gate, verifiability) already lives in a career-strategy skill; call it conditionally instead of duplicating it.
- The actual sending mechanism (browser typing, screenshot confirmation, account protection) already lives in a messaging skill; hand only approved replies to its reply mode.
- Split this way, the heavy career-strategy file loads only when a job or recruiter message actually exists, and sending logic is never duplicated. An inbox with no new messages, or all no-action, ends inside this skill alone: the cheapest-token path.

## Step 0: Browser auto-selection (mandatory, before browser automation)

Always use the browser on the local machine the agent is running on. List connected browsers, select the one marked local, and if none is local, show the connected list and ask for a selection. If no browser is connected, ask the user to open the browser extension and connect, then wait.

## Step 1: Fix the time window

- Use the period the user specifies: "last night" means roughly the previous evening through early morning; also "today", "last 3 days", and similar.
- With no specification, the default is threads where the sender spoke most recently and the principal has not yet replied. Who spoke last is a more reliable criterion than an absolute time range.

## Step 2: Scan the inbox

1. Open the messaging inbox and keep the default sort: focused tab, all, newest first.
2. **Never use the Unread filter.** It drags in months-old unread messages and cannot isolate recent arrivals; always scan from the top of the focused tab, newest first.
3. Fetch the whole conversation list as text in one call. The list text carries sender name, last-message time, preview, and whether the preview starts with "You:", so individual thread clicks are unnecessary at this stage.
4. Keep only threads satisfying both conditions:
   - Last-message time inside the Step 1 window
   - Last speaker is the other party; a preview starting "You:" means the principal already replied and the conversation is closed, so exclude it
5. Open only candidate threads individually and read the full body. Never open non-candidates; this is where tokens are saved.

## Step 3: Low-cost first classification

Classify each candidate from its body before calling any heavy skill:

- **Recruiter or job offer**: title proposals, "opportunity", "founding", "Head of", hiring language for a specific position, recruiter-profile InMail
- **Deal or founder inbound**: company introduction, funding mention, product or partnership proposal, directly relevant to investment work
- **Networking or reconnect**: greetings, coffee-chat proposals, conference or event follow-ups
- **No-action**: threads effectively closed with replies on both sides, obvious spam or advertising, automated notifications needing no reply

## Step 4: Route by type

- **Recruiter or job offer**: call the career-strategy skill, passing the message body itself as a stand-in for a formal job description, and request function-axis judgement, screening-gate, and verifiability checks. Summarise the result into the digest. Also request the position character as read from the body and the points the hiring manager emphasises, and write the reply draft inside that frame: no generic template replies, no added facts.
- **Deal or founder inbound**: note only that it could continue into a sourcing or meeting-notes workflow if it looks like a new sourcing candidate; never chain automatically inside this skill, since that judgement is the principal's. Write any immediately needed reply (meeting confirmation, material request) directly here.
- **Networking or reconnect**: write a short reply matched to the message context, without calling the career-strategy skill.
- **No-action**: one digest line marked "no action needed". No reply draft, no long body quotation.

When a recruiter or job message leaves the sender's identity or the named company unclear (no real name, or treated as confidential), cross-check by web search. If unconfirmed, mark it "unverifiable" and never write estimates as fact.

## Step 5: Present the digest

Present all results as a digest. Per item: sender, received time, type, a one-to-two-line core summary (compressed to one line for no-action items), the recommendation (reply proposed or no action needed), and the reply draft where applicable.

List no-action items only, with no detailed description; the longer the digest, the more the items that matter get buried.

## Step 6: Approval wait and sending

Get the principal's approval per reply candidate; natural-language responses such as "send", "skip this one", or "change it like this" are enough, with no fixed commands required.

Hand only approved items to the messaging skill's reply handoff for actual sending, passing together:
- The other party's name and, where possible, the thread URL
- The approved final reply text, not rewritten
- The fact that the principal already approved sending, so the messaging skill skips its own confirmation gate and enters the sending step directly

Never send unapproved or skipped items. When several items are approved at once, process them in order and report each result briefly after sending: sender name and send time.

## Account protection principles

Reading and replying in one's own inbox is a normal usage pattern for the account owner, with a different risk profile from mass-scraping other profiles or repeatedly auto-opening job-search pages. Even so, hold these principles:

- Pages this skill opens automatically are limited to the principal's own messaging inbox and threads inside it.
- Do not open unrelated profile, search, or job-posting pages unless needed for classification or verification.
- When sender identity confirmation is needed, prefer web search over in-network exploration.

## Relationship to other skills

- **Career-strategy skill**: owns fit-judgement logic for job and recruiter messages. This skill only requests the judgement and never duplicates function-axis or screening-gate logic.
- **Messaging skill**: owns the sending mechanism (browser typing, confirmation gate, account protection). This skill only hands over approved text.
- **Sourcing and meeting-notes workflows**: mention as a next step only when a deal inbound looks like a new sourcing target; never chain automatically. Triage ends at judgement and proposal; execution follows the principal's separate instruction.

## Token efficiency notes

- One list-text call covers the inbox; never repeat screenshots per thread.
- Call the career-strategy skill conditionally, only for messages confirmed as recruiter or job type; never run it heavily over the whole inbox every time.
- No-action threads get a one-line summary, never detailed body quotation.
- Non-candidate threads (outside the window, or already answered by the principal) are filtered from list text alone and never opened.

## Error handling

| Situation | Response |
|-----------|----------|
| Inbox list fails to load | Wait 2-3 seconds and retry once; on continued failure, report and stop |
| Candidate thread body fails to load | Skip that thread, mark "confirmation failed" in the digest, continue with the rest |
| Career-strategy result is ambiguous | Summarise and pass on the result as received; add no unilateral judgement |
| Sender or company identity unconfirmable by web search | Mark "unverifiable"; never state it as fact |

## Claim-level review gate

- Review scores are auxiliary indicators. The actual pass criterion is the claim ledger.
- Split the deliverable into verifiable claims and link each claim to source grounds, classifying it as confirmed, partially confirmed, or conflicting/unresolved.
- If a core claim is unresolved, the document does not pass, regardless of score. A partially confirmed claim unrelated to the conclusion may pass with a flag; a claim the conclusion depends on must be reinforced or deleted. When sources conflict, no definitive wording until checked against the primary source.
- Report the score together with claim counts: total, confirmed, partially confirmed, unresolved.
