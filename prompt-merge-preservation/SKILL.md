# Merge Prompts Without Losing Instructions

## Snapshot before touching anything

- Fetch the full current text of every prompt, job body or instruction block in the merge before drafting the merged version. A title, a summary or a remembered shape is not the prompt, and the newest approved additions are the parts memory drops first.

- Save each original verbatim somewhere it survives the edit, such as a dated file in the workspace, before any overwrite or deletion. Run records and past outputs are not a backup, since a block added after the last run appears in neither.

- Treat an original you cannot fetch in full as a stop, not a gap to write around. Say which prompt could not be read whole and merge only after it is readable, because replacing text you never saw cannot be checked afterward.

## Inventory every block

- Split each original into its instruction blocks and list them, including appended guidance, output format rules, exclusions, thresholds and delivery instructions. Mark blocks the user approved or added separately, since those carry intent a rewrite tends to flatten.

- Map every block to one outcome in the merged prompt, kept as written, merged with a named counterpart, or dropped for a stated reason such as true duplication or a user decision. A block with no outcome is a block about to be lost silently.

- Keep approved wording verbatim when a block is kept. Paraphrasing an instruction while merging it changes thresholds, formats and exceptions in ways nobody approved, and the change is invisible in a summary of the merge.

- Separate finding a merge from executing it. When the user asked how two jobs could merge, or asked for duplicates to be reviewed, present the block map and the proposed merged prompt first, and overwrite or delete only on the word that covers that step.

## Verify after saving

- Read the saved merged prompt back from where it now lives and diff it against the block inventory, block by block. A save confirmation proves something was stored, not that every block survived into it.

- Delete or disable the job being merged away only after that check passes. Deleting the source first removes the last copy of any block the merged version missed.

- Report the merge as the block map, what was kept, what was combined and what was dropped and why, plus where the verbatim originals are kept. A count of jobs before and after does not tell the user what instructions they still have.

- Check the first run after a merge against the block map, since a dropped format or exclusion rule shows up as wrong shaped output before anyone rereads the prompt.

## When something was already lost

- Say plainly which block is missing, what it covered and whether the original text is recoverable, in the same message that reports the merge. Do not fold the loss into a success summary.

- Label any rebuilt block as a reconstruction and name the parts whose wording is uncertain. Never present reconstructed text as the user's original, and leave the acceptance of the reconstruction to the user.


## Alternatives for better results

- Keep both jobs running and disable only the duplicate output when the prompts overlap in topic but differ in instructions. Deduplicating delivery is reversible in a way that merging prompts is not.

- Merge into a new job and retire the originals after one clean run of the merged version, when the scheduler allows it. The originals stay readable as the reference until the replacement has proven itself.
