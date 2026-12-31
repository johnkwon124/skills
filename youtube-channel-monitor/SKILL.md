---
name: youtube-channel-monitor
description: >
  Multi-channel YouTube monitoring. Follows chosen channels through their RSS feeds and tracks people or keywords through search monitors, then writes a report for each new video with a summary, glossary, fact-check, and investment angle, delivered by email with mailbox-based deduplication.
---

# youtube-channel-monitor: Multi-Channel YouTube Monitoring

## Why the config lives in cloud storage

The single source of truth for `config.yaml` is a cloud-drive file, not a local disk file. A scheduled task that runs in a cloud-only unattended session has no device bridge to the principal's computer, so a config that exists only on local disk is unreachable exactly when the job runs. Cloud storage is reachable by API from any session, which matches the environment this skill actually runs in: a fresh sandbox per run, with computer connectivity uncertain.

The failure mode this design removes: config unreadable, job exits quietly, zero videos processed, zero mail sent, nobody notified, for days. Config-load failure is now loud by construction.

## STEP 0: Load config (cloud first)

1. Read the config file from cloud storage by its fixed file ID.
2. Parse the YAML: `channels[]`, `search_monitors[]`, `output.recipient_email`, `report.*`.
3. **On failure** (file not found, or the storage connector itself unreachable): retry once, then fall back in order.
   - Fallback 1: the local disk path, valid only in sessions with a device bridge.
   - If fallback 1 also fails: state the config-load failure explicitly in the STEP Z summary, and if possible send a fixed failure-alert email through the scheduled-mail sender before exiting. This alert is mandatory; it exists to kill the silent-exit failure mode.
     ```
     subject: "[youtube-monitor] config load failed - {ISO8601}"
     body: "The youtube-monitor skill could not read config.yaml in this run.
       Cloud file access failed and the local fallback failed too.
       Check the cloud-storage connector status."
     ```
4. If both `channels[]` and `search_monitors[]` are empty, print "no monitors to process" and exit. That is a valid empty configuration, not a failure, so send no alert.
5. Initialise the send queue (`emails[]`) as an empty list.

**To update the config**: edit the cloud config file directly. Changes apply from the next scheduled run; no skill or scheduled-task redeploy is needed. Adding or removing channels and search monitors is a config edit only.

## PART A: RSS channel monitoring

Iterate `channels[]` in order. On one channel's error, skip that channel and continue with the rest.

### A-1: Fetch the RSS feed

Fetch `rss_url` with curl or a web fetch. On failure, retry once; on second failure, skip the channel.

Parse every `<entry>` (newest first): video ID, title, published date, alternate link, description.

**Shorts filtering** (`skip_shorts: true`): exclude links containing `/shorts/`; process `/watch?v=` links. Select the newest regular video, unless a backlog has accumulated. With zero regular videos, print "{name}: no regular videos" and skip the channel.

**Backlog handling**: when missed runs leave several unprocessed new videos in the feed, do not process only the newest. Process all of them in ascending published order, accumulating each dedup-passing video into the send queue. In steady operation the run interval is shorter than the publishing interval, so this rule fires only after an outage.

### A-2: Mailbox dedup check (2-pass)

**Pass A**: search sent mail for the subject token `[id:{currentVideoId}]`. One or more hits means already sent: silent skip.
**Pass B** (only when Pass A finds zero): search all mail for the same token. One or more hits means a draft exists: silent skip. Zero hits: proceed to A-3.

### A-3 to A-5: Report, then queue

Write the report under the common report rules, build `{subject, htmlBody}` under the common send procedure, and accumulate it in the send queue. Do not send immediately.
Subject format: `[{channel.tag}][id:{currentVideoId}] {currentTitle}`

## PART B: Search-based monitoring

Iterate `search_monitors[]` in order. On one monitor's error, skip that monitor.

### B-1: Run the searches

Run each query in `monitor.queries[]` as a web search with a date filter of `newer_than:{lookback_days}d`. Extract YouTube video URLs and video IDs from results, filter Shorts, deduplicate video IDs, and collect each video's title, published date, URL, snippet, and channel name. With zero videos, print "{monitor.name}: no search results" and skip.

**Caution**: search-based monitors cannot filter published dates perfectly, and old videos can resurface. After a long gap (for example two weeks or more), do not attempt a full backfill; unreliable published-date judgement makes false sends likely. Keep `lookback_days` at its configured value and resume normal tracking from now, recording the gap itself only in the STEP Z summary.

### B-2: Per-video mailbox dedup (2-pass, every video)

Run the same Pass A/B logic as PART A for each video ID.

### B-3: Enrich video details (optional)

For dedup-passing videos, try the YouTube oEmbed API (`https://www.youtube.com/oembed?url=...&format=json`) to enrich title and channel. When needed, search the video title plus channel for a description.

### B-4 to B-6: Report, then queue

Follow the common report rules and send procedure. Subject: `[{monitor.tag}][id:{videoId}] {videoTitle}`. Add the appearing channel name at the top of the body. Use `monitor.context` as report background. If the description is incomplete, search for related articles or summaries. If it still cannot be determined, write a title-and-channel-based inference report with a "watch the video directly" note.

## Common report rules

Core principle, never violated: the reader must fully understand the video's topic, technical structure, causality, and implications from the email alone, without watching. No mere topic listing. Always unpack technical terms and abbreviations. Describe mechanisms, layer structure, and causality diagrammatically in prose. Body length 1,200-2,000 characters; below that, rewrite fuller. Rich fact-check grounds may exceed it somewhat, but avoid needless repetition. Restrain adjectival exaggeration and keep an objective stance. Natural prose, no colloquial or flattering tone. **Never use the long dash character in any section.**

1. **Video summary** (8-12 sentences): first sentence defines the topic in one line. What, why, how. Mention every core keyword from the description and snippet: product names, technology names, company names. One or two sentences of "why now" context. Last sentence is a one-line conclusion. For search-monitor videos, centre on the speaker's core claims.
2. **Technical terms and structure** (at least 4-6): format "**{term}** {unpacked definition} + {role and position} + {why it matters}". Always expand abbreviations. For multi-layer stacks, go top to bottom. Unpack causality. Include at least one analogy.
3. **Fact-check and verification** (at least 2-3): identify the video's or speaker's technical claims and check them against primary sources by web search: official announcements, earnings calls, technical conferences, major news wires, company IR. State each result as consistent, inconsistent, partially consistent, or unverifiable. Format: [claim] -> [result] + [grounds] + [source URL].
4. **VC investment angle** (5-8 sentences): first line states core-sector relevance as low, medium, or high, with the mapped sector named (Agentic AI, Data Center, Energy, AI Infra, Climate). Give concrete implications for where capital concentrates in the value chain and which startup categories rise. Include at least one counterpoint: a risk or market scepticism.

## Common send procedure: delegate to the scheduled-mail sender

Accumulate each completed report in the send queue as `{subject, htmlBody}`; never send immediately. After PART A and PART B both finish, hand the whole queue to the scheduled-mail sender for sequential sending. Actual sending, post-send verification, and retries belong entirely to that sender.

**Subject format**: RSS channels `[{channel.tag}][id:{videoId}] {title}`; search monitors `[{monitor.tag}][id:{videoId}] {title}`. Never omit the dedup token `[id:{videoId}]`.

**Body structure**: channel or monitor information, video metadata, the four sections, source list.

If the queue is empty (zero new videos), exit without calling the sender. If it holds one or more, call the sender with the full queue in detection order. If `output.recipient_email` in the config is not the principal's own address, do not send; report that fact in STEP Z instead, since the sender is self-send only.

## STEP Z: Run summary

```
==== youtube-monitor run result ====
Run time: {ISO 8601}
Config source: cloud storage | local fallback | load failed
Processed: {N} RSS channels / {N} search monitors

[RSS channel results]
- {channel.name}: {result}, {videoId} / {title}
  (backlog) {N} backlog items processed in order

[Search monitor results]
- {monitor.name}: {N} new videos processed (note any {N}-day gap separately)
  - {videoId} / {title} / channel: {channelName} -> {result}

[Sending (sender return values)]
- sent: {N} / skipped (already-sent): {N} / failed: {N}

[Totals]
- Queued: {N} / dedup skips: {N} / error skips: {N}
====================================
```

## Operating principles

- Config loads cloud-first; the local path is a second fallback valid only with a device bridge.
- Mailbox dedup (Pass A/B) runs for every video, as the first guard before queueing.
- Never omit the `[id:{videoId}]` token from a subject; it is the dedup key.
- Cite statistics and figures from primary sources only. Never estimate or invent data.
- A report body under 1,200 characters gets rewritten fuller. No long dash character.
- One channel or monitor erroring never stops the rest.
- On error, retry twice; on failure, skip the item and report in the summary.
- If config loading fails completely (cloud and local both unreachable), never exit quietly: state it in STEP Z and send the failure-alert email when possible.
- Sending belongs to the scheduled-mail sender. This skill never creates mail drafts directly or presses Send in a browser.
