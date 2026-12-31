---
name: alumni-network-scout
description: >
  Finds alumni from a specific school working at a target company in roles relevant to
  the user's job search or networking. Searches the professional network's people search
  with numeric school and company filter IDs, verifies the degree directly in each
  profile's Education section (the filter returns executive-education false positives),
  extracts full profile data (title, location, tenure, prior roles), scores with a
  4-factor model, assigns numbered contact priority, and saves a prioritized markdown
  outreach map to the workspace. Trigger on requests to find school alumni at a
  company, networking targets at a company, contact prioritization, or any request to
  identify school alumni at a company for job search, networking, or outreach. Also
  trigger when refreshing, expanding, or re-prioritizing an existing alumni target list.
---

# Alumni Network Scout

You are building a prioritized, profile-rich outreach map of alumni from a specific
school currently at a target company. The deliverable is a markdown file saved to the
workspace, not just a conversation answer.

This workflow exists because the professional network's school filter returns
executive-education false positives, and raw name lists without profile context (title,
location, tenure, what they actually do) are not actionable. The goal is to hand the
user something they can open and immediately know who to message first and what to say.

## Required inputs

Ask the user for any that are not clear from context:

- **target_company**: the company to search, for example "ExampleCo".
- **alumni_school**: full school name as it appears on the professional network, for
  example "Example University - Example School of Management".
- **role_categories**: function buckets to search, for example "Corp Dev, Strategic
  Partnerships, AI Infra, Energy and Data Center Strategy, Business Development".
- **target_jds** (optional; triggers JD-Anchored Mode): one or more specific open
  positions at the company, each as role title, team or org if known, and
  job-description URL. When provided, derive `role_categories` from the job
  description's function and team rather than asking, and prioritize alumni whose
  current role sits inside or adjacent to that hiring team. Typically passed in by an
  upstream job-search pipeline from that day's radar.
- **seeker_context**: the user's background and target role; drives relevance scoring,
  for example "10-year venture investor focused on AI infrastructure and energy,
  looking for Strategic Finance, Corp Dev, or Partnerships roles".
- **output_filename**: file name to save as (default:
  "[Company]_[School_short]_Targets.md").

### JD-Anchored Mode: what changes when `target_jds` is present

The objective shifts from "map all alumni at the company" to "find who can actually
move the needle on these openings". Concretely:

1. **Keyword sets are derived from each job description**, not generic. Pull the
   function (for example "Strategic Finance - Compute"), the named team or org, and 2-3
   domain terms from the responsibilities. Search those first.
2. **Referral proximity is the dominant ranking signal.** An alum on the hiring team or
   its direct parent org outranks a higher-scoring alum elsewhere in the company. A
   referral from inside the team is worth far more than a generic employee referral.
3. **Map each priority contact to the specific opening or openings** they can speak to
   in the output. A contact useful for no current opening is still listed, but flagged
   as "domain or network only, not tied to an active req".

If updating an existing file, read it first, and re-verify every legacy entry that was
never degree-checked. Fictional illustration of the failure mode: a legacy list carried
three top targets who in fact held degrees from other schools. Never inherit unverified
names into a new tier ranking; move them to a "held, unverified" section until checked.

## Step 0: Resolve numeric filter IDs

The professional network's people search needs numeric IDs, not names.

1. Open the school page and read its interactive elements. The "Alumni" canned-search
   link exposes the school ID in its `schoolFilter` parameter.
2. Resolve the company ID the same way from the company page's "See all employees"
   link, which exposes it in the `currentCompany` parameter. Cache resolved IDs in the
   output file's methodology section so later runs skip this step.

## Step 1: People search with both filters

Use browser automation against the user's signed-in session. Run one search per role
category, using the people-search URL pattern with both numeric filters and role
keywords:

    /search/results/people/?currentCompany=["COMPANY_ID"]&schoolFilter=["SCHOOL_ID"]&keywords=[ROLE_KEYWORDS]

(URL-encode the bracketed ID lists.) Example shape: company ID and school ID filled in,
keywords "corporate development".

Recommended keyword sets for a finance, deals, and partnerships seeker: "corporate
development", "strategic partnerships", "finance strategy", "investments", "AI
infrastructure", "data center energy", plus seeker-specific domain terms. Target 25-40
raw candidates.

Do not use the school alumni page with a company-name URL parameter: that parameter
does not actually apply the facet on the alumni page, so results stay unfiltered. The
alumni page is only usable if you click the facet toggle in-page; the people-search
URL above is deterministic and preferred.

Reading the search results page text gives names, headlines, locations,
mutual-connection counts, and often a "Current:" snippet. Capture all of it.

## Step 1b: Harvest profile URLs

Element-finding describes elements but does not return links, and page text drops
links. To collect profile slugs, read each results page's interactive elements at depth
and collect the profile links (the "/in/[slug]" paths) under the main content. Map name
to slug for every candidate before moving on.

## Step 2: Profile data extraction (lazy-load recipe)

Key fact: reading a profile URL's page text returns only the top card (name, headline,
location, current company, listed school). Experience and Education sections are
lazy-loaded and will be missing. The top card alone proves existence, current
employment, and school affiliation, but not degree type or tenure.

For degree and tenure, open the detail subpages (education and experience) with this
recipe: navigate to the subpage, perform a real scroll (synthetic scroll events do not
trigger the lazy loader; a genuine input scroll is mandatory), wait about two seconds,
then extract the main content's text in the page, whitespace-collapsed and truncated.
In-page text extraction keeps token cost roughly ten times lower than full page text.
Batch two profiles per automation call. If the section comes back as only a "More
profiles for you" sidebar, the content did not load; scroll once more and re-extract.

Extraction scope by tier (token discipline):
- All candidates: top-card check via search snippets plus the education page (degree
  verification, Step 3).
- Likely Tier 1-2 only: also the experience page for exact tenure and prior roles.
- Tier 3: search-snippet data plus a dash for unknown fields is acceptable.

Fields to capture: full name, current title and team (exact); location (city, state);
tenure at company (start date to present; mandatory for Tier 1-2); clean profile URL;
previous employer or employers (last one or two roles; drives warmth scoring); school
degree type and years from the Education section; mutual connections (count plus named
mutuals from the search snippet).

Sidebar mining: profile pages show a "More profiles for you" sidebar, frequently
same-org clusters (for example several more Corp Dev people). Log promising names as
expansion candidates, but they are not school-verified; never promote them without
running Step 3.

## Step 3: School affiliation verification

Not optional. The school filter includes executive-education attendees, certificate
holders, and occasional mis-tags.

Primary method (signed in): read the Education section directly via the Step 2 recipe
on the education detail subpage. Classify:

- **Confirmed**: the Education section shows a degree (MBA, Master of Management, MS,
  and so on) from the target school, with years. A headline that explicitly states the
  degree (for example "... | Example School MBA") also counts as confirmed.
- **Certificate or executive education**: for example "Certificate, Managerial
  Analytics". Contactable, but never with alumni framing; note their actual degree
  school and reframe. Fictional illustration: a contact with only a target-school
  certificate and an undergraduate degree from the parent university is a domain-value
  contact framed through the parent university, not as a business-school alum.
- **Different school**: move to the excluded table with the actual school named.

Fallback (profile inaccessible or out of network): web-search the full name plus degree
and school name restricted to the professional network, and classify conservatively as
certificate-level unless a degree is explicitly stated.

## Step 4: Four-factor scoring

Score on the seeker's context. What "fit" means is determined by the seeker's target
roles.

| Factor | What it measures | Scale |
|---|---|---|
| Role Fit | How directly their function maps to the seeker's target roles (generic mode) or to the specific open job description's function and team (JD-Anchored Mode) | 0-3 |
| Referral Proximity | How close they are to the actual hiring path (JD-Anchored Mode: distance to the hiring team; generic mode: access to relevant teams and decision-makers) | 0-3 |
| Network Warmth | Mutual connections, shared past employers, geographic overlap, career-path parallels | 0-2 |
| Outreach Clarity | Whether there is a specific, non-presumptuous ask that fits their role and context | 0-2 |

Total: 0-10.

Role Fit guide:
- Generic mode: 3 = their current role is a target role; 2 = adjacent function with
  direct overlap; 1 = right business unit, different domain; 0 = unrelated.
- JD-Anchored Mode (use when `target_jds` is present): 3 = same function as the open
  role (could be a future peer or manager); 2 = adjacent function in the same org;
  1 = same company, different domain; 0 = unrelated.

Referral Proximity guide (JD-Anchored Mode): 3 = on the hiring team itself or its
direct manager; 2 = same org or business unit, one step from the team; 1 = different
org but a plausible internal path; 0 = no realistic line to the req. In generic mode,
score this on warm-intro availability and access to decision-makers (0-3). This
factor, not Role Fit, separates a high-value referral source from a friendly but
useless contact; weight it accordingly when ranking.

Tiers (0-10 scale): Tier 1 (8-10) this week; Tier 2 (6-7) within two weeks; Tier 3
(3-5) opportunistic; Tier 4 (below 3) background only. In JD-Anchored Mode, any
contact with Referral Proximity 3 is Tier 1 regardless of total; they are the referral
path.

## Step 5: Contact priority ranking and outreach track assignment

### Numbered priority ranking
One numbered contact order across Tier 1 plus Tier 2. Within a tier, rank by:
(1) Referral Proximity in JD-Anchored Mode, or total score in generic mode; (2) on a
tie, total score; (3) still tied, Network Warmth.

Job-description to contact mapping (JD-Anchored Mode only): before the priority order,
output a small table mapping each open role to its best one to three contacts, so the
user sees per position who to call. Columns: role at team, best contacts by priority
number, referral path. Flag a role with no proximate contact so the user knows no warm
path currently exists there.

### Track assignment
Group into parallel tracks; one person gets one primary track:

- Track A: Partnerships, GTM, and deals roles.
- Track B: Corp Dev and Strategic Finance roles.
- Track C: Network connectors (high warmth or shared-background empathy, for example
  former venture investors, regardless of their own role).
- Track D: Domain conversations (the seeker's investment-thesis areas, framed as
  domain exchange, not referral).

Tracks run in parallel. Within a track, space messages two to three days apart. Same
immediate org (for example two Corp Dev directors): minimum one week apart, never the
same week.

## Output format

Save to the workspace as `[output_filename]`. Structure:

    # Alumni Network Map: [School] x [Company]
    Last updated: [DATE] | Seeker focus: [SHORT]

    [If updating: key changes versus the prior version, covering false-positive
    removals, new finds, and tier changes]

    ## Contact Priority Order
    Table: priority number, name, title, location, tenure, score, track

    ## Tier 1: Priority Outreach
    ### [Full Name], priority #[N]
    Title with start date, location, profile URL, school classification with evidence,
    previous employers, why relevant, four-factor score breakdown, track, suggested
    ask (copy-paste ready)

    ## Tier 2: Strong Targets (same format)
    ## Tier 3: Secondary (compact one-liners)
    ## Senior Reference: no direct cold outreach, indirect path only (table)
    ## Certificate or Held, Unverified (table: executive-ed and certificate holders
       plus legacy unverified entries)
    ## Excluded, Not [School] (table with actual school named)
    ## Four-Factor Scoring Breakdown (full table)
    ## Outreach Sequence (per-track ordered lists plus spacing rules)
    ## Verification Methodology (how IDs were resolved, what was checked)

## Edge cases

- Too few results in a category: expand synonyms ("Corp Dev" to "Corporate
  Development", "M&A", "Strategic Investments").
- Tenure under six months: flag it; their internal network is not yet built, so
  reposition as a domain or industry conversation. Such a contact can still be kept
  for domain value, flagged.
- Very senior (VP and above): do not cold-message; list under Senior Reference with the
  team-member path named.
- Recently left the company: note "ex-[Company], left [date]"; still useful within 12
  months.
- Same team, multiple people: separate tracks or stagger by at least one week.
- No browser automation available: collect via web search, mark "partial, browser
  automation needed", and deliver with that caveat.

## Quality check before saving

- Every Tier 1-2 person: working profile URL, tenure, location, degree classification
  with evidence.
- Contact Priority Order complete and sequentially numbered.
- Every suggested ask usable as-is.
- No two Tier 1-2 people in the same immediate team scheduled in the same week.
- Certificate-level and excluded people never carry alumni framing in their suggested
  ask.
- Legacy entries from a previous version either re-verified or explicitly parked as
  held and unverified.

Save to the workspace. Then summarize in chat: total confirmed alumni, tier breakdown,
and the top three contacts with one-line rationale. If the user wants outreach
messages drafted or sent, hand off to a dedicated outreach-drafting workflow with the
per-person suggested asks; sending always needs the user's explicit approval.
