# Skills for venture investing workflows

A set of reusable skills for research, deal evaluation, meetings, monitoring, writing, and agent operations. Each folder holds a `SKILL.md` with the instructions, plus optional `references/` and `scripts/`. They are written to be tool-agnostic. Adapt the inputs, sources and output formats to your own setup.

All examples use fictional companies. Figures in the templates are placeholders, not data.

## Research and reports

- [`sector-deep-dive-report`](./sector-deep-dive-report): Covers an entire investment sector or technology, from pain point through competitive landscape, market conditions, regulation, key players, risks, and conclusion.
- [`sector-market-map`](./sector-market-map): Scores startups across an investment sector on investors, founders, and partnerships, then outputs a workbook and a sector overview report.
- [`theme-memo-writer`](./theme-memo-writer): A short, issue-driven memo on one theme, technical inflection, or open debate, built around competing hypotheses and ending in a watch list.
- [`research-topic-scanner`](./research-topic-scanner): Reviews recent reading and signal sources on a daily or weekly schedule, scores topic candidates, and returns a ranked shortlist of about ten deep-research topics with rationale and supporting company facts.
- [`weak-signal-scanner`](./weak-signal-scanner): Watches non-mainstream sources, such as preprints, open-source trending lists, technical forums, niche newsletters, new-fund first bets, accelerator batches, and technical conference papers, for early signals that mainstream news does not cover, and returns a scored digest.

## Deal evaluation

- [`deeptech-pitch-memo`](./deeptech-pitch-memo): An early-stage investment memo on a single company or a single technology bet, built through a research pass, a writer pass, and a question-and-answer loop between the two.
- [`pre-diligence-report`](./pre-diligence-report): Written just before formal diligence, this report covers a single company in depth, with footnoted sources, a SWOT, funding and deal dynamics, structural debates framed as competing hypotheses, and a diligence checklist.
- [`deal-one-pager`](./deal-one-pager): Turns web research and an optional meeting transcript into a one-page company introduction for a pipeline or investment-committee meeting, with every fact tied to a source in a claims ledger.
- [`startup-screening-scorecard`](./startup-screening-scorecard): Rates one startup or a batch of startups on a 100-point rubric (investor quality, founding team, notable backers, strategic fit, traction), assigns an A-to-D grade, and recommends a next action.
- [`narrative-weekly`](./narrative-weekly): Converts raw weekly notes into a polished narrative CEO briefing, 60-70 words per item with implication framing.
- [`weekly-deal-context`](./weekly-deal-context): Produces keyword-driven blocks of at most 40 words per deal or item as quick-reference briefs alongside the weekly narrative.
- [`startup-scouting`](./startup-scouting): Daily non-funding startup scouting via product launches, partnerships, conference appearances, executive hires, and press releases, with dedup and funding buckets.
- [`geothermal-domain-pack`](./geothermal-domain-pack): Geothermal core-terms knowledge pack with investment-judgement implications per term.
- [`companies-to-source`](./companies-to-source): Merged daily sourcing pipeline that collects new startup candidates from funding and signal sources, deduplicates against prior outreach, and ranks them for review.
- [`alumni-network-scout`](./alumni-network-scout): Maps alumni and warm-intro paths into target companies through school and employer networks, with verification before any outreach.
- [`pitch-day-sourcing`](./pitch-day-sourcing): Extracts the startup list from a shared pitch-day or demo-day deck link, enriches each company with web research, filters by target region, and ranks them into priority tiers against your investment focus before writing a formatted Excel sourcing list.

## Meetings

- [`investor-meeting-notes`](./investor-meeting-notes): Converts a meeting transcript, raw notes, or just a company name into an analytical meeting note, covering four meeting types, a first startup meeting, a startup follow-up, an investor or LP meeting, and a conference session.
- [`premeeting-notes`](./premeeting-notes): Prepares an investor-grade company brief before a meeting, with no meeting record required: verifies public primary sources, picks one canonical value per metric, and delivers English and Korean DOCX notes with matching PDFs plus inline Key Questions.
- [`meeting-prep-brief`](./meeting-prep-brief): Prepares a pre-meeting note that leads with a plain 30-second explanation of what the other side does, then the decision at stake and ready-to-ask questions.
- [`spoken-panel-prep`](./spoken-panel-prep): Prepares panel, interview, or recruiter-screen answers that answer directly with one deep example, plus matching keywords and a cheat sheet.
- [`conference-recap`](./conference-recap): Writes a first-person conference recap note with sector themes, session analysis, and investment implications.
- [`conference-report`](./conference-report): For a conference you just attended, assembles a DOCX report covering sector theme diagnosis, session deep dives with analysis, briefs for sessions missed, meeting cards for startups and investors met, and a conclusion with investment implications.
- [`web-transcript-extractor-otter`](./web-transcript-extractor-otter): Pulls the full raw transcript of an otter.ai recording using browser automation and saves it as a .txt file in a local scratch folder.
- [`web-transcript-extractor-soniox`](./web-transcript-extractor-soniox): Pulls the full raw transcript of a Soniox recording, from either the Smart Scribe (standard) or Translator (bilingual, live-translated) list, via the Soniox web or desktop app, and saves it as a .txt file in the local Downloads folder.

## News and monitoring

- [`weekly-vc-news-curation`](./weekly-vc-news-curation): Scans five tiers of public sources across three configurable focus areas, selects the top items per sector, and produces a table document plus short insight notes for the items you pick.
- [`vc-news-digest`](./vc-news-digest): Sorts items from Google Alerts and similar feeds by sector, flags relevance as HIGH or MEDIUM, and delivers one daily or twice-daily digest email, optionally in a second language.
- [`daily-tech-news-digest`](./daily-tech-news-digest): Assembles a daily, sector-first tech news digest as a styled HTML email, with curated sources, per-item investment insight, a funding table, and a pre-send QA gate.
- [`youtube-channel-monitor`](./youtube-channel-monitor): Follows chosen YouTube channels through their RSS feeds and tracks people or keywords through search, then writes a report for each new video with a summary, glossary, fact-check, and investment angle.

## Writing and email

- [`newsletter-writing-workflow`](./newsletter-writing-workflow): Handles topic selection, first drafts, reviewer feedback, and a pre-publish check for a personal analytic newsletter.
- [`newsletter-draft-writer`](./newsletter-draft-writer): Moves a finished markdown post into a newsletter platform's web editor and saves it as a draft, never published.
- [`professional-email-drafting`](./professional-email-drafting): Drafts strategic emails and short messages for a senior investor, such as founder outreach, investor updates, replies, and introductions.
- [`email-attachment-send-checklist`](./email-attachment-send-checklist): Runs a pre-send checklist for an email with attachments, confirming recipient, subject, body and files before it goes out.
- [`humanizer`](./humanizer): Rewrites AI-sounding English prose so it reads like the writer, without changing what it says. Adapted from blader/humanizer by Siqi Chen (MIT; see the LICENSE file in that folder).
- [`hand-drawn-blog-visuals`](./hand-drawn-blog-visuals): Makes the short video illustration and diagram set for a selected blog or newsletter draft, as a sketch that builds up from a real image or as clay stop motion.
- [`own-voice-blog-drafting`](./own-voice-blog-drafting): Drafts or rewrites blog posts in the writer's own unaided voice, learned from posts written without AI help.
- [`humanizer-korean`](./humanizer-korean): Rewrites AI-sounding Korean prose so it reads naturally, pattern by pattern. Adapted from blader/humanizer (MIT).
- [`sourcing-summary-email`](./sourcing-summary-email): Compiles meeting notes on recently sourced startups into a five-bullet-per-company summary email draft for a team.

## Quality and tooling

- [`document-fact-gate`](./document-fact-gate): Puts a document (docx, md, or txt) through a four-stage fact-check pipeline, covering mechanical lint, fresh-context claim verification, fail-closed merge, and a writing-standard gate.
- [`deliverable-trust-scoring`](./deliverable-trust-scoring): Layers tiered verification gates, a document-level confidence score, a persistent verification audit log, and a periodic consistency sweep on top of a fact-check pipeline.
- [`skill-token-audit`](./skill-token-audit): Flags token cost and quality problems in a library of skill files (SKILL.md), such as unclear triggers, dead references, duplicated guidance, and over-built agent chains.
- [`product-composition-risk-check`](./product-composition-risk-check): Flags hidden risks in what a product or price actually includes before a purchase decision is made.
- [`skill-handyman`](./skill-handyman): Diagnoses, batch-fixes, repackages, and redeploys skills across a skill ecosystem end-to-end whenever a bug, cross-skill conflict, duplication, or global-policy violation is found.
- [`inbox-triage`](./inbox-triage): Scans a professional-network inbox, classifies new inbound by type, and proposes replies with approval-gated sending.
- [`browser-task-handoff`](./browser-task-handoff): Hands online form work to the principal's own browser, filling every field and stopping before consent, signature, and submit.
- [`cross-model-review-packet`](./cross-model-review-packet): Packages a document and its sources for independent cross-model review with a fixed prompt and merge rules.
- [`pipeline-doctor`](./pipeline-doctor): Audits scheduled automation pipelines for silent failures, stale outputs, and broken handoffs.
- [`skill-packager`](./skill-packager): Checks a skill folder and packages it as a versioned zip, with a single top-level folder, an updated changelog, and its references.

## Agent operations

- [`endpoint-evidence-reporting`](./endpoint-evidence-reporting): Carries an instructed task past its intermediate packet, draft, or selection to the endpoint the instruction implies, and reports the result itself with evidence and the exact user action or approval still owed.
- [`scheduled-handoff-delivery`](./scheduled-handoff-delivery): Checks a scheduled or background worker handoff against what the job promised, traces each item to its original source, and fills or verifies any gap before delivering.
- [`purpose-gated-agent-teams`](./purpose-gated-agent-teams): Runs a multi-agent team or pilot mission so the team advances on its own in parallel, grades work material by integrity level without a team pass/fail verdict, and stops the user only at researched decision points.
- [`prompt-merge-preservation`](./prompt-merge-preservation): Merges, replaces, or deduplicates scheduled task prompts and instruction blocks while preserving every approved block verbatim.
- [`referent-pinning`](./referent-pinning): Pins the exact account, sender and recipient, source folder, person, app surface, agent, step owner, or order scope before a send, batch change, sign-in, or relayed order.
- [`email-watch-watermarks`](./email-watch-watermarks): Keeps a scheduled inbox watch honest about what it checked, so a disconnected mailbox never silently swallows new mail.

- [`job-search-action-board`](./job-search-action-board): Unattended evening job-search pipeline: collects positions, maps alumni referral paths for eligible ones, and maintains an action board with a fail-loud guarantee.

## Media and presentation

- [`dense-visual-decks`](./dense-visual-decks): Builds dense, visual slide decks where tables and graphs carry the argument.
- [`avatar-reference-fidelity`](./avatar-reference-fidelity): Captures a reference image set to a stated pass bar and generates avatar images or video from it while holding the original face, features, proportions, and contour.
- [`event-ticket-phone-cards`](./event-ticket-phone-cards): Presents event ticket options as phone-friendly cards for quick comparison.

## Personal investing

- [`13f-guru-tracker`](./13f-guru-tracker): Quarterly 13F tracking of a verified roster of notable investors with quarter-over-quarter holdings comparison, plus a weekly congressional-trading check against official filings.
- [`equity-advisor`](./equity-advisor): Manages a US listed-equity portfolio and surfaces new candidates, with guru-lens labeling and a mandatory fact-gate pass before delivery.

## Team design and anonymization

- [`job-team-design.md`](./job-team-design.md): Design for a multi-agent job-hunt team, with experience translation first and rebuttal reserved for hard gaps.
- [`work-team-design.md`](./work-team-design.md): Design for a multi-agent work team, with comprehensive collection, claim ledgers, and integrity levels instead of pass/fail verdicts.
- [`work-team/`](./work-team): Work-team modules for meeting notes, due diligence, and portfolio tracking.
- [`ANONYMIZATION_CHECKLIST.md`](./ANONYMIZATION_CHECKLIST.md): The checklist every file in this repository passes before committing, covering identifier removal, indirect identification, and pre- and post-commit scans. The actual denylist stays outside the repository.
