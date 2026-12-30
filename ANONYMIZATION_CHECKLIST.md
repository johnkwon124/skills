# Anonymization Checklist

Use this checklist before committing any file to this repository. Every
committed file must be in English and fully anonymized. A reader must not be
able to identify the principal, the firm, any affiliated organization, any
portfolio company, or any live or historical deal from the file, its path,
its examples, or its commit message.

## Core rule: keep the denylist private

- [ ] Keep the actual list of banned names and terms outside this repository.
      Never commit the denylist itself; publishing the banned terms would
      publish the identifiers this checklist exists to remove.
- [ ] Scan against the private denylist before every commit, including
      spelling variants, abbreviations, initials, usernames, and codenames.
- [ ] Treat a single hit as a failed check. Rewrite the passage; do not
      commit and plan to fix it later.

## Replace identifiers with generic roles

- [ ] Replace personal names with a generic role such as "the principal,"
      "the reviewer," or "the operator."
- [ ] Replace the firm and any affiliated organization, fund, team, or
      internal unit with "the firm" or an equally generic description.
- [ ] Replace portfolio companies, deal targets, counterparties, and
      advisors with "the company," "the target," or a generic sector label.
- [ ] Replace internal systems, tools, workflows, and agent or project
      codenames with a generic description of the function they perform.
- [ ] Remove email addresses, usernames, account names, profile links,
      document IDs, calendar details, and local file paths.
- [ ] Remove schools, hometowns, office locations, and other biographical
      details unless they are generic and carry no identifying value.

## Check for indirect identification

- [ ] Review combinations, not only single terms. A sector plus a deal
      size plus a date can identify a transaction even with every name
      removed.
- [ ] Generalize or remove unique figures, dates, milestones, board roles,
      meeting counterparts, and internal process details that only one
      firm or person would match.
- [ ] Check examples and sample data. Invented examples must not be thinly
      disguised versions of real companies, people, or deals.
- [ ] Check filenames, directory names, headings, image alt text, and the
      commit message with the same standard as the file body.
- [ ] Apply the stranger test: could a reader who knows the industry infer
      the firm, the principal, or a portfolio company from this file alone
      or combined with the rest of the repository? If yes, rewrite.

## Language and content checks

- [ ] Confirm the file is entirely in English, including comments,
      examples, quoted text, and metadata.
- [ ] Confirm no non-English script remains anywhere in the file.
- [ ] Remove secrets: passwords, tokens, API keys, account numbers, and
      recovery information must never be committed, even in examples.
- [ ] Prefer generic categories over third-party product names. Name a
      public product only when the workflow genuinely requires it and the
      mention reveals nothing about internal systems or accounts.

## Mechanical scans before committing

Run these against every file in the commit, then read the full text once
by eye. Scans catch literals; only reading catches indirect identification.

- [ ] Private denylist scan (case-insensitive, fixed strings), with the
      denylist file kept outside the repository:

      grep -RInFf <private-denylist-file> <files-to-commit>

- [ ] Non-English script scan: search for any non-ASCII characters and
      confirm each remaining one is intentional punctuation or a symbol.
- [ ] Email and URL scan: search for "@" and "http" and confirm every hit
      is generic, public, and non-identifying.
- [ ] Number scan: search for currency amounts, percentages, and dates,
      and confirm none of them, alone or combined, identifies a real
      transaction or person.

## Pass criteria and after committing

- [ ] Commit only when every scan returns zero identifying hits and the
      manual read passes the stranger test.
- [ ] After committing, read the committed file back from the repository
      and repeat the denylist scan on the committed version.
- [ ] Report the commit link and the scan result together; a commit
      without a reported scan is not verified.
- [ ] If an identifier is found after committing, stop and escalate
      immediately. Deleting it in a later commit does not erase it from
      history, so treat the exposure as real until history is rewritten
      and any exposed secret is rotated.
