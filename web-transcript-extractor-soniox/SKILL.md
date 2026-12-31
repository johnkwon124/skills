---
name: web-transcript-extractor-soniox
description: >
  Extracts the full raw transcript of a recording from a web transcription app, either its standard recording list or its live-translated bilingual list, via the web app or the desktop app, saved as a .txt file in the local Downloads folder. Companion primitive to a sibling transcript extractor for another app: same contract, different source app. Use whenever another skill needs a transcript from this app as input, or when the user asks to fetch or extract a meeting transcript from it. If not found in the standard list, check the translated list next before reporting no match, because bilingual live-translated calls live there. Handles recordings of any length. Pure extraction primitive: no summarization or formatting; the caller owns downstream processing.
---

# web-transcript-extractor-soniox: Transcript Fetch Primitive

## Contract

**Input**: search keyword (company or meeting name) plus optional date preference ("latest" by default, or `YYYY-MM-DD`).

**Output**: absolute path to `{Recording Title}.txt` in the local Downloads folder on the machine the agent is actually driving. Raw transcript text with speaker labels and timestamps preserved, no truncation. This is scratch input for the caller; do not relocate it into a notes folder or any cloud-synced folder.

Note: this app appends no vendor suffix to the exported filename; it is exactly the recording title.

## Workflow

### 0. Decide which surface to use: web app (default) or desktop app

The app exists in two forms sharing one account and the same recordings: a web app reachable through browser automation, and native desktop apps with nearly identical UI. Both surfaces list the same recordings and produce byte-identical transcript content.

**Default to the web app** whenever a connected browser can reach it. Reason, confirmed by testing both paths end to end: clicking a download-format button in the web app fires an ordinary browser download straight into the configured Downloads folder, with no dialog and nothing outside the tab. The desktop app's equivalent button instead opens a native OS "Save As" dialog every time, and that dialog does not default to Downloads; it opens at whatever folder the OS or app last pointed at. A native Save As dialog sits outside any browser tab, so browser tools cannot see or click it; only full computer-use can drive it. Fewer moving parts, fewer failure modes: web app first.

Use the **desktop app** path only when: (a) the user explicitly asks for it, (b) no browser is connected or reachable, or (c) the web session is broken while the desktop app is already signed in.

**Identity check, first, regardless of path, every time:**

1. **Web route**: list connected browsers. If two or more are connected, do not guess from device names; ask the user to confirm which physical machine they are actually on before touching anything. Historically, most failures in this family of skills traced back to driving the wrong physical browser, not anything wrong with the target app.
2. **Desktop route**: this runs on whichever machine is reachable via the device bridge. Confirm the device, request access to the app if not already granted this session, then open the application.

If a login screen appears on either surface, stop, tell the user to sign in, and do not proceed.

### 0.5. Which section: standard list or translated list?

The app keeps two separate recording lists under one account, both reachable from the same left nav but **not cross-listed**. A recording that exists only in the translated list will not show up in a standard-list search, and vice versa.

- **Standard list**: single-language transcription recordings. Default starting point; most recordings live here.
- **Translated list**: live-translated, bilingual recordings. Look here when: (a) the standard search returns zero results for a recording the user says exists, (b) the user describes the meeting as bilingual or mentions live translation, or (c) the user explicitly says to check the translated list.

Default to the standard list first. If that search comes up empty, check the translated list next **before** reporting "no matching recording". Do not stop at a standard-list miss and ask the user without trying the translated list first.

### 1A. Locate the recording (web app, standard list)

1. Open a browser tab and navigate to the web app; it lands on the standard recording list once logged in.
2. Click the search field and type the keyword. The list filters live as you type, grouped by date, most recent first within each group.
3. Click the recording's title text to open its detail page. The row overflow menu only offers move, view, and delete; view lands on the same detail page, so clicking the title is one step faster.

If zero results, try a looser keyword once; also check the organization switcher in case the recording lives under a different organization. If still nothing, go to the translated list (1A-T) before reporting "no matching recording".

### 1A-T. Locate the recording (web app, translated list)

1. In the left nav, click the translated-list item. This switches to its own recording list, separate from the standard list.
2. Same search pattern as 1A: click the search field, type the keyword, click the recording title to open its detail page.
3. If zero results here too, try the looser keyword and organization-switcher checks from 1A, then stop and report "no matching recording" (checked both lists).

### 1B. Locate the recording (desktop app, standard list)

The desktop window shows the identical UI: organization switcher, projects, standard list, translated list, voice typing, settings in the left nav. Click the standard list if not already there, then repeat the search-field and click-title steps from 1A using computer-use clicks and typing against coordinates read off a screenshot.

If zero results, go to 1B-T before reporting "no matching recording".

### 1B-T. Locate the recording (desktop app, translated list)

Click the translated-list item in the same left nav, then repeat the search-field and click-title steps from 1B. This assumes the desktop translated list behaves like the desktop standard list and is not yet verified end to end on the desktop app; treat it as best-guess until confirmed on an actual run. If it does not behave as expected, fall back to the web path (1A-T) and note the discrepancy when reporting.

### 2A. Export (web app, standard list)

1. On the recording detail page, click **Download** at top right, next to Share, Move, and Tags.
2. In the download modal, under **Include**: speaker names are on by default, leave them; turn **Timestamps** on, since they default off. Leave language labels off unless the recording is multilingual and the user specifically asked for language tags.
3. Under **Download as**, click **Plain text (.txt)**. This fires an immediate browser download, no dialog and no extra click.
4. Wait about 2 seconds.

### 2A-T. Export (web app, translated list)

1. On the recording detail page, click **Download**, same as 2A.
2. The translated-list download modal has an extra content option, since the recording carries both original-language and translated text. Choose **Source only** to get the original-language transcript; that is what the caller almost always wants. Do not default to a bilingual or translated-only export unless the caller explicitly asked for the translation. Keep speaker names and timestamps on, same as 2A.
3. Under **Download as**, click **Plain text (.txt)**. Same immediate-download behavior as 2A.
4. Wait about 2 seconds.

### 2B. Export (desktop app, standard list, computer-use only)

1. On the recording detail page in the desktop window, click **Download**, a downward-arrow icon at top right. On a narrower window it may collapse behind the overflow menu next to Share.
2. Same Include toggles as 2A: speaker names and timestamps on.
3. Click **Plain text (.txt)**. This opens a native OS "Save As" dialog. **Do not save to whatever folder it defaults to**; it is not reliably Downloads.
4. Click into the file-name field, select all, and type the full destination path directly, into the Downloads folder with the recording title as filename. The OS save dialog accepts a full path typed into that field and navigates to the folder while setting the filename in one step.
5. Click **Save**.
6. Unlike the web app, which auto-appends a numbered suffix on a name collision, the native dialog prompts to overwrite an existing file of the same name. Type a distinguishing suffix into the filename yourself first if the existing file should be preserved.

### 2B-T. Export (desktop app, translated list)

Same steps as 2B, with the **Source only** content option from 2A-T selected if the modal offers it on desktop too. This desktop translated export is likewise not yet verified end to end. If the Include options differ from what 2A-T describes, note the discrepancy when reporting rather than guessing.

### 3. Verify and read

1. If the local Downloads folder is not already a connected directory this session, request access to that path.
2. List the Downloads folder and match by filename, or by most recent modification time if the exact title is uncertain.
3. Read the file directly. No file explorer, no clipboard, no DOM scraping. Format:

   ```
   {Recording Title}

   [MM:SS] Speaker N:
   utterance text...

   [MM:SS] Speaker N:
   next utterance...
   ```

### 4. Return

Return the absolute path to the raw transcript file in Downloads. The caller reads from there and owns deciding what, if anything, gets saved into the notes folder; it should be the caller's own finished output, not this raw transcript file.

## Do not

- Do not confuse this transcription app with similarly named unrelated transcription companies. Web searches for its export mechanics can surface another company's help articles; verify the domain before trusting anything found that way.
- Do not assume the desktop app's Save As dialog defaults to Downloads; confirmed it does not. Always type the full destination path into the file-name field.
- Do not try to drive the desktop app's native Save As dialog with browser tools; it is outside any browser tab and invisible to them. Use computer-use tools instead.
- Do not skip the browser-identity or device check when multiple browsers are connected; guessing wrong burns a whole run against a machine the user is not looking at.
- Do not relocate the raw transcript into a notes folder or any cloud-synced folder. It is scratch input; only the caller's finished deliverable belongs there.
- Do not use a platform-specific shell for local file operations this skill or its callers need when a portable shell is available; keep file handling consistent with the caller's convention.

## Failure handling (2-try rule)

| Failure | Retry | Escalate |
|---|---|---|
| Multiple browsers connected, unclear which is real | Always resolve via the confirmation flow, never guess from device names | If confirmation times out, report and wait |
| Search returns zero results in the standard list | Try a looser keyword once, check the organization switcher, then check the translated list before giving up | Report "no matching recording" (checked both lists) |
| Search returns zero results in the translated list too | Try a looser keyword once more | Report "no matching recording" |
| Download modal does not open | Reload once, re-click Download | Report "download panel did not load" |
| Desktop Save As dialog opens at an unexpected default location | Retype the full destination path once | Report status, note the default-location quirk |
| Downloaded file not found in Downloads after about 5 seconds | Wait 5 more seconds, re-check once | Report status; for the desktop path, re-confirm the typed path pointed at Downloads |
| File found but suspiciously small, near 0 bytes | Retry export once | Report "download appears incomplete" |
| Session logged out mid-flow | Stop immediately | Report "session expired, please sign in" |

After 2 retries on any stage, stop and report status. Do not silently continue.

## Caller integration

Invoke this skill first when the input source is a recording in this app, standard or translated; then read the returned .txt file as the transcript source. Callers are meeting-note, conference-report, and deal-summary skills, and any other skill that treats a sibling extractor's output as its transcript input. Callers do not need to know in advance which list a meeting lives in; this skill checks both and reports which one it found the recording in.

The caller owns web-search supplementation, fact-checking, speaker-name and spelling correction, analysis, formatting, the final deliverable, and deciding what, if anything, gets saved to the notes folder.

**Internal-meeting caveat**: a purely internal team meeting, with no external counterparty, does not fit an external-meeting note structure. Produce a simpler internal meeting log instead of forcing it through that pipeline, and confirm with the user rather than defaulting silently. This applies regardless of which transcription app the source came from.
