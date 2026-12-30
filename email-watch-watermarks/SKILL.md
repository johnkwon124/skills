# Email Watch Watermarks

This amends the shipped email skill for one case it does not cover, a scheduled watch that polls an inbox and remembers a last-checked watermark between runs.

## Advance the watermark only after a successful read

- Treat the watermark as a claim that mail up to that time was actually checked. Move it forward only after a read that covered the whole interval since the old watermark.

- Leave the watermark untouched when the read fails for any reason, including a disconnected account, a missing token, or a connector error. Record the run as blocked in its result and name the unchanged watermark, so the unchecked interval stays visible.

- Never describe advancing the watermark in a failed run as duplicate protection. It does not prevent repeats, it skips mail nobody read.

## Handle the gap when the mailbox comes back

- Expect the watermark to be old after an outage. That staleness is the record of the gap, not a corrupt value to reset quietly.

- On the first successful read after a gap, search back to the old watermark instead of resetting it to now in silence. Summarize what arrived during the gap with a count and the few items that need action, capped so a long outage does not dump the whole inbox on the user, and say so when the connector cannot return the full gap.

- Advance the watermark only after that catch-up summary is produced. State the gap period it covered, so the user can tell a quiet inbox from an unchecked one.

- Follow a silent-reset rule only when the user explicitly chose one for that watch. A silent-reset step written into a job body is unconfirmed, not the user's choice, because a body the agent wrote earlier cannot prove the user agreed to skip unread mail. A stale-watermark step that fires before any read is attempted is still a silent reset.

- When a run reaches that step, or you find it while setting up or repairing a watch, skip the reset and leave the watermark at the gap start. Record the run as blocked with the gap start, propose the exact body change replacing the reset with the catch-up summary above, and change the job only after the user agrees.

- Surface that proposal once. Check the chat and memory for an earlier proposal on the same watch before proposing, and stay quiet while one is already waiting for an answer.


## Alternatives for better results

- Store the watermark beside a short run log that records each successful read and each blocked run. The log makes a gap auditable after the fact instead of leaving the watermark to speak for itself.

- When a watch stays blocked across many runs, surface the reconnection step once with the gap start time rather than repeating the same failure every run. Send it in the same message as a pending body-change proposal, not as a second ask.
