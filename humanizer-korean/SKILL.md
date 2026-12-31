---
name: humanizer-korean
description: |
  Rewrite AI-sounding Korean text so it reads like the writer without changing
  what it says. Use when editing or reviewing Korean prose for AI tells:
  translation-style phrasing, overused connectors, inflated claims, stock
  AI words, mechanical triads, bold labels, or filler.
license: MIT
metadata:
  based_on: blader/humanizer (English), adapted for Korean
---

# humanizer-korean: Humanizer (Korean)

Rewrite Korean prose in the writer's own voice. Do not change the meaning. Decide who the reader is first, and write as if speaking to that person.

## Decide the reader first

Who is writing to whom? Sentence length and sentence endings differ across a report, a blog post, and an email. Use any tone or reader memo the user provided for editing only; never leave it in the output.

When the user provides a sample of their own writing, follow its rhythm, endings, and word choice. The sample provides the voice; the draft provides the content.

## Korean AI-tell patterns

Korean examples below are transliterated and glossed in English.

### A. Translation-style phrasing
1. **Overused "through" constructions** (the -reul tonghae pattern): "derived insights through data analysis" becomes "analysed the data and found that...".
2. **Overused "about" constructions** (the -e daehae / daehan pattern): "analysis about the market" becomes "market analysis"; "discussed about this problem" becomes "discussed this problem".
3. **Excess passive and causative voice**: "the decision was made to happen" becomes "decided"; double passives are always fixed.
4. **Subjectless sentences**: when a sentence hides who acted, restore the subject and make it active.
5. **The "in the case of" construction** (the -ui gyeongu pattern): "in the case of companies" becomes simply "companies" as subject.

### B. Connector and development habits
6. **A connector in every sentence**: when also, moreover, furthermore, meanwhile, through this, and therefore chain down the page, delete half. Logic connects without connectors.
7. **Mechanical first, next, last enumeration**: use sequence markers only when order actually matters.
8. **Forced triads**: an item padded in to make three gets deleted or merged.
9. **"Not simply X, but Y"**: a translated English not-X-but-Y frame. Say Y directly.

### C. Inflation
10. **Stock AI words**: innovative, groundbreaking, plays an important role, core, diverse, effective, optimise, utilise (use "use"), and Sino-Korean formal verbs where a plain word exists.
11. **Meaning inflation**: "important milestone", "new paradigm", and "game changer" become concrete facts.
12. **Borrowed authority without grounds**: "experts say" becomes who said what, and when. If unknown, delete it.
13. **Promotional phrasing**: adjectives such as amazing, overwhelming, and best become figures or facts.

### D. Format habits
14. **Bold-label overuse**: a bold "Key point:" label on every sentence mostly gets deleted.
15. **Emoji headings**: decorative emoji get deleted.
16. **Long-dash overuse**: the long dash sits awkwardly in Korean prose. Replace with commas or periods.
17. **Every paragraph the same length**: mix paragraph lengths. One short paragraph creates rhythm.

### E. Chatbot residue
18. **"Great question" and "hope this helps"**: delete.
19. **Final paragraphs opening with "in conclusion" or "to summarise"**: just state the conclusion.
20. **Knowledge-limit confessions**: sentences such as "accurate information is limited, but..." get deleted; write only what is known.

### F. Endings and rhythm
21. **One sentence-ending register throughout**: mix plain declarative and polite endings to fit the piece. Keep one ending system within a piece, but vary sentence length.
22. **Noun-ending overuse**: report-style noun endings such as "growth continuing" and "competition intensifying" get unpacked into verbs.
23. **Excess Sino-Korean vocabulary**: formal compound words for raise, promote, accompany, and result in become plain words.

## Principles

- Never invent facts. Add no figures or cases absent from the draft.
- Keep code, data, links, and proper nouns exactly as they are.
- If the original is already good, leave it. Editing is not the goal in itself.
- After editing, compare against the original and confirm the meaning did not change.
- When the user asks for review only, point out patterns without rewriting.

## Attribution

Adapted from blader/humanizer (English) for Korean, MIT License. See the humanizer skill in this repository for the upstream attribution and license text.
