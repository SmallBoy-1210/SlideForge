# Token synthesis: what counts as the deck's own design

Rules for merging `_deck-tokens.yaml` reports into `design-library/shared-tokens/`. Written
during Phase 9 token extraction, because three separate findings turned out to be the same
principle.

## The principle: not every colour on a page is the deck's design choice

A shared token is evidence of how *teams building competition decks* make visual decisions. Three
distinct sources of colour on a page are **not** that, and each was found independently:

1. **Applied marks — three forms, none of them the team's.**

   a. *Distributor watermark, text form.* The compendium decks carry a 45-degree grey "Crack Tank"
   mark from the club that redistributed them. Letting its `#808080` into a palette would record a
   redistributor's stamp as design intent. `dewatermark.py` removes this form.

   b. *Distributor watermark, raster form — where de-watermarking silently fails.* `dewatermark.py`
   deletes the *text operator* that draws the mark. Where the mark is an **image** instead, the
   surgery finds nothing, reports success, and the page reaches extraction still carrying it.
   Confirmed on `marketing-colgate-transcend-2025` and `marketing-p-g-peakathon` (the second found
   unprompted by an extraction agent) — a faint blue diagonal on every page of both.
   **A stripped manifest flag is therefore not evidence that a deck is clean:** it means the text
   form was removed, nothing more. The standing list lives in
   `workflows/learning/watermark_register.py`, which ledgers what extraction agents found while
   reading renders.

   *A mechanical detector was tried and abandoned, deliberately.* A geometric scan can find the
   mark only where it is a **separate image object** with its own bounding box. Where it is
   **composited into an existing photo's pixels** — which is how several of these decks carry it,
   in the agents' own words "baked into this photo" — there is no object to measure and object-level
   analysis cannot see it at all. Rendered pixels are the only view that catches both forms, which
   is what the agents read. Recurrence-based detection is likewise useless: images appearing on
   every page returns nearly every deck, because logos do too.

   c. *The competition organizer's own watermark.* A different artefact again, applied by the
   organizer to a submitted deck. `finance-hul-finace-finals-2024-watermarked` carries a residual
   dark-box fragment on its p001 hero photo; the Crack Tank distributor text is verified fully
   stripped from that file, so the remnant is the competition's own. Both per-slide extraction and
   token extraction flagged and excluded it independently.

2. **Borrowed third-party collateral.** Several decks paste in screenshots, charts and
   infographics carrying another organisation's branding — one carries a different institute's
   logo outright. That page's visual system was authored by someone else.

   Two sub-cases worth naming, because both were initially misread as watermarks:
   - *Stock-provider attribution.* `strategy-ey-quest` reuses satellite-map clip art carrying a
     visible "vector-images.com" mark and an Adobe Stock credit. That is the stock library's
     attribution, not a distributor mark and not deck design.
   - *Interface chrome inside a screenshot.* `strategy-flipkart-wired-7-0-hr-track` p010 shows
     large "Flipkart" ghost text that sits strictly **inside** a pasted dashboard screenshot's
     frame. Verified as the depicted tool's own UI, not a mark applied over the page. The test is
     whether the mark respects the screenshot's boundary.

3. **The analysed company's own brand.** *(Found 2026-07-26 during finance token extraction.)*
   Stock-pitch and company-analysis decks tend to **wear their subject's brand as the entire deck
   identity** — `finance-bikajifoods-stockpitch` is red/gold because *Bikaji* is red/gold;
   `finance-exchequer-iima-netmeds` is teal/cyan/green because *Netmeds* is. The team chose to
   adopt a brand, but they did not design that palette.

All three must be excluded from **shared** tokens and recorded instead as **family-level
overrides**, consistent with CLAUDE.md's existing rule that institutional brand systems live as
overrides referencing shared tokens.

## The distinction that makes case 3 tractable

The same agent found the contrast that operationalises it:

- **Company-analysis / stock-pitch decks** wear the subject's brand (Bikaji, Netmeds).
- **Comparison / investment-thesis decks** use a team- or institution-authored template
  (`finance-exchequer-iima-pharmeasy` carries an IIM Lucknow crest over a generic purchased
  template, unrelated to any of the five companies it analyses).

So the question to ask of each report is not "what colours are here" but **"whose brand is this?"**
If the answer is the analysed company's, the palette is subject-derived and belongs in an
override.

## What genuinely is shared-token evidence

Conventions that recur across decks with *unrelated* brands. The same batch produced a candidate:
a diagonal-arrow-plus-`%CAGR` chart annotation habit appearing independently in two decks with no
shared palette — that is a finance-analyst convention, not either deck's idiosyncrasy.

Look for this shape: **same device, different brands.** It is the inverse of the lineage problem
— there, the same brand across decks meant *less* evidence than it appeared; here, the same device
across brands means *more*.

## Organizer-supplied templates: a register

Four competitions are now confirmed to hand teams pre-built chrome. That chrome is the sponsor's
design, not the team's, and counting it as cross-deck agreement inflates whatever it touches.
**How much it matters depends entirely on how far it reaches:**

| Competition | Reach | Consequence |
|---|---|---|
| RB Global Challenge | **Every page** — gradient banner + "rb" triangle + footer badge, pixel-identical | Deck chrome is almost entirely not the team's; only body content is |
| MakeMyTrip Young Turks | Title **and** closing bookends | Bookend treatment is not team evidence |
| Asian Paints Canvas 2020 | Title slide only | Content-page systems remain fully independent |
| WinZO BOSS | Title slide only (purple-shard composition) | Same — and it explains a surface similarity across three decks that is *not* lineage |

The Canvas and WinZO cases are the instructive ones: in both, three decks share a title slide and
share nothing else, so title-slide similarity proves nothing while content-page agreement remains
real evidence. Always ask how far the supplied asset reaches before discounting a deck.

## Team habits: the discount that shared-token synthesis actually needs

The lineage rule above asks "same submission?" That misses the commoner case: **one team entering
many unrelated competitions.** Eleven teams here authored more than one deck; Lucknow Nawabs
authored six, Luminaries five.

Their *content* is independent — different sponsors, cases, years. Their **design habits are not**,
and design habits are precisely what a shared token is. Two worked examples:

- `others-redefine` and `others-renew` share two named authors, and share a chevron-breadcrumb
  top-nav that appears **nowhere else in the corpus**. Read as two decks, it is a cross-brand
  convention. Read correctly, it is one team's habit.
- The corpus's `numbered circular step-badge` candidate has its strongest instances inside that
  same pair — so its apparent cross-brand support is weaker than the deck count suggests.

**But this must be tested per team, never assumed.** Lucknow Nawabs across two competitions showed
*no* durable house style: the apparent overlap was both decks independently adopting Asian Paints'
colours, and their execution discipline diverged sharply (0.85 vs 0.55). Luminaries does carry
habits across competitions. Same institution, opposite answers.

`workflows/learning/team_attribution.py` lists candidate groups. Its output is a lead, not a
finding — confirm authorship from title-page or footer chrome first.

## The corpus is ~80% one institution

**51 of the 64 decks that name an institution are IIM Lucknow** (next largest: XLRI at 3). Every
corpus-wide token claim therefore describes an IIM Lucknow-weighted vocabulary rather than
case-competition design in general. Publish the concentration alongside the tokens; a convention
held across many teams, sponsors and years is still real, but a downstream project deserves to know
whose convention it is.

## Template-sharing check

Decks from one competition may share an organizer-supplied template, in which case their apparent
cross-deck agreement is not independent evidence.

- **`finance-exchequer-iima-netmeds` vs `-pharmeasy`: NOT templated.** Same competition, zero
  shared visual system. Confirmed independent submissions.
- **Asian Paints Canvas: SETTLED — the organizer supplies the title slide, nothing else.**
  Resolved 2026-07-28 across 8 of 10 Canvas decks, including the hardest test (three decks, same
  competition, same *year*).

  **Title slide: templated.** All three 2020 decks carry a pixel-identical shell — same twisted
  purple/orange ribbon corner art, same "ap" swirl wordmark, same red brush-stroke "CANVAS 2020"
  banner, same product-photo lineup along the bottom edge. This holds even for the IIM Calcutta
  deck whose content pages share nothing with the other two. **Three different content systems,
  one identical title shell** is decisive.

  **Content pages: not templated, and the shell stops recurring.** Across 2021-2023 there is no
  shared grid, breadcrumb convention, title background, icon source — not even a consistent
  rendering of the Asian Paints logo file. By those years the organizer title shell is gone too.

  **Consequence: Canvas content-page agreement IS independent evidence.** But title-slide chrome
  from 2020 is *not* — do not read the ribbon/wordmark/banner lockup as three decks converging on
  a title treatment. It is one organizer asset counted three times.

  **A softer finding, deliberately not promoted.** All three of 2021-2023 lean toward Asian Paints'
  own logo hues, but at wildly different strengths: total chrome adoption in 2021, abandoned on
  2022's title page for generic stock, thin and genre-conventional by 2023. That is convergent
  brand-courtesy by independent teams, not a house style — per-deck family-override material, not
  a shared token.

- **IDFC decks: possible template lineage — needs a call.** `finance-idfc` and
  `finance-idfc-fame-2024` are different teams in different years, yet share IDFC crimson as the
  dominant structural colour, full-width maroon header bars with reversed labels, a red
  dashed-border box grid, and "Team [name] | IIM Lucknow" footer chrome.

  **The distinction that matters here:** shared *palette* alone would be case 3 above — both teams
  adopting the sponsor's brand, which is expected and not template-sharing. But the convergence
  extends to **layout and chrome**, which brand adoption does not explain. That is either a
  genuine template lineage or two IIM Lucknow teams working from a shared internal house style.
  Either way it weakens their independence. Flagged for orchestrator ruling; do not treat these
  two as fully independent sources until resolved.
