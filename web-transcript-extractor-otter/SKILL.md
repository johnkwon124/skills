---
name: web-transcript-extractor-otter
description: >-
  Extracts the full raw transcript of a recording from otter.ai via browser automation and saves it as a .txt file in the local Downloads folder. Use whenever another skill needs an otter.ai recording as input, or whenever the user asks to fetch or extract a meeting transcript from otter.ai. Handles 30-minute to 2-hour-plus recordings. Pure extraction primitive: no summarization, analysis, or formatting. The caller skill owns downstream processing.
---

# web-transcript-extractor-otter: Transcript Fetch Primitive


---

## Contract

**Input**: search keyword (company / meeting name) + optional date preference ("latest" default, or `YYYY-MM-DD`).

**Output**: absolute path to `{RecordingName}_otter_ai_transcript.txt` in the local Downloads folder on the machine the agent is actually driving (e.g. `C:\Users\{user}\Downloads\`). Raw transcript text, speaker labels and timestamps preserved, no truncation. This is scratch/temp input for the caller - do not relocate it into the notes folder or any Drive-synced folder (see "Do not").

---

## Workflow

### 0. Browser identity check - do this first, every time

This step exists because most of this skill's historical failures traced back to the agent being connected to the wrong Chrome browser instance (e.g. a macOS browser when the user was actually working on a Windows PC), not to anything wrong with Otter or Chrome itself. Downloads, local paths, and File Explorer checks are all meaningless if they're happening on a different machine than the one the user is looking at.

1. Call the connected-browsers list.
2. If exactly one browser is connected, proceed directly.
3. If two or more are connected, do **not** guess from device names like "Browser 1" / "Browser 2" - these are not distinguishable by name alone. Use the browser-switch confirmation, which broadcasts a confirmation prompt to every connected Chrome extension, and ask the user to click **Connect** on the machine he's actually using (he can name it there too). Only proceed once that resolves.

### 1. One-time Chrome download settings (only relevant if Step 3 exports stop landing in Downloads)

Two settings at `chrome://settings/downloads` matter:

- **Location** must be a plain local folder, e.g. `C:\Users\{user}\Downloads` - never a Google Drive- or OneDrive-synced folder. Downloading straight into a cloud-sync folder causes Chrome's temp-file-to-final-filename rename step to hang indefinitely, leaving an orphaned `.com.google.Chrome.*` placeholder file that never completes (confirmed reproducible during testing).
- **"Ask where to save each file before downloading"** must be **off**. If it's on, every export opens a native OS Save-As dialog that lives outside the browser tab's DOM - invisible and unclickable by any of the browser tools - and the download stalls forever waiting on it.

The agent cannot navigate to `chrome://` pages (blocked at the extension level). If downloads aren't landing in Downloads, ask the user to check/fix these two settings once, manually - it's a one-time, per-machine setting, not a per-run step.

### 2. Locate the recording

1. Open a browser tab
2. Navigate to `https://otter.ai/home`
3. Click the search field, type the keyword, pick the first (most recent) result unless a date was specified
4. Click into the recording page

If a login page appears -> stop, tell the user to sign in, do not proceed.
If zero results -> stop, report back.

### 3. Export

1. Click the **Export** icon - the up-arrow icon between the copy-link icon and the "..." menu, immediately right of the **Share** button. (Do not confuse it with the copy-link icon directly next to Share, or the "..." overflow menu - both sit right next to it.)
2. In the panel, confirm: **Transcript** on, **File format** = `txt`, **Show speaker names** on, **Show timestamps** on, "Combine paragraphs of the same speaker" / "Combine all paragraphs" / "Remove Otter branding" all off, **Highlights and Comments** off, **Audio** off. These are Otter's defaults on a fresh export - take one screenshot to confirm rather than assuming blindly, since Otter can remember a previous session's settings.
3. Click **Export**.
4. Wait about 4-5 seconds.

### 4. Verify and read

1. If the local Downloads folder isn't already a connected directory this session, request access to that directory.
2. Search for `*{keyword}*.txt` in that folder. Otter may append `(1)`, `(2)`, etc. if a same-named file already exists from an earlier run - when in doubt, match on most-recent modified time (`ls -lt` via bash on the mounted path) rather than filename alone.
3. Read the file directly. No File Explorer, no computer-use, no clipboard needed at this stage - this is the entire point of using Export over the old DOM-scraping method (v1) or the clipboard route (evaluated and rejected - see "Do not").

### 5. Return

Return the absolute path to the raw transcript file in Downloads, e.g.:
```
C:\Users\{user}\Downloads\{RecordingName}_otter_ai_transcript.txt
```
Caller skill reads from there. Caller owns deciding what - if anything - gets saved into the notes folder; it should be the caller's own finished output (meeting notes, one-pager, etc.), not this raw transcript file.

---

## Do not

- Do not use the "Copy transcript" clipboard menu option as the primary path. Otter does copy the full untruncated text, but there is no reliable way for the agent to read the OS clipboard back after a browser-automation-driven click - the browser doesn't treat that click as a trusted gesture for clipboard access. It only works if the user does the copy himself. Since Export is fully automatable end to end (once Step 0/1 are right), Copy Transcript is unnecessary as a default path.
- Do not use the old chunked-JavaScript DOM-scraping method from v1. Export supersedes it and avoids the about 1,000-character for script reads and page-text reads truncation limits entirely, with far fewer tool calls.
- Do not point Chrome's download Location at a Google Drive-synced folder, and do not try to "fix" a stalled download by waiting longer - it will not complete. This is a structural conflict between Chrome's download-finalize step and cloud-sync folders, confirmed reproducible.
- Do not attempt to navigate to `chrome://` pages - blocked at the extension level. Ask the user to make any needed settings change manually, once.
- Do not skip the Step 0 browser check when multiple browsers are connected, and do not pick one based on generic device names alone - confirm via the browser-switch prompt.
- Do not relocate the raw transcript into the notes folder or any other Drive-synced folder. It's scratch input; only the caller's finished deliverable belongs there.

---

## Failure handling (2-try rule)

| Failure | Retry | Escalate |
|---|---|---|
| Multiple browsers connected, unclear which is real | n/a - always resolve via browser-switch confirmation, never guess from device names | If confirmation times out, report and wait |
| Search returns zero results | Try a looser keyword once | Report: "no matching recording" |
| Export panel doesn't open | Reload once, re-click | Report: "export panel did not load" |
| Downloaded file not found in Downloads after about 5s | Wait 5 more seconds, re-check once | Report status and point to the Step 1 settings (Location / "ask where to save") as the likely cause |
| File found but suspiciously small (e.g. near 0 bytes) | Retry export once | Report: "download appears incomplete" |
| Session logged out mid-flow | Stop immediately | Report: "otter.ai session expired - please sign in" |

After 2 retries on any stage: stop and report status. Do not silently continue.

---

## Caller integration

Invoke this skill first when the input source is an otter.ai recording; then read the returned .txt file as the transcript source. Callers are meeting-notes, conference-report, and deal one-pager skills.

Caller owns: web-search supplementation, fact-checking, speaker name / spelling correction, analysis, formatting, final deliverable, and deciding what (if anything) gets saved to the notes folder.

