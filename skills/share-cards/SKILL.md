---
name: share-cards
description: Make shareable result cards (1080x1350 lossless PNG) for model results, in the share-cards design: plain-language headline, jargon defined on the card, one chart or table per question, the author's model visually strongest, honest footnotes. Use when asked for result images, LinkedIn/X cards, a carousel, or "make an image of these numbers".
---

# Share cards

Turn measured results into 1–3 cards (usually 2) that a stranger understands on a phone in ten seconds and that hold up to scrutiny.

## Before designing

1. Collect the exact numbers from their source files (never from memory). Note sample sizes, number of runs, what differs between compared systems.
2. Write the one question each card answers. Card 1 = the headline result; card 2 = what it means for a user (waits, cost, which device it fits).
3. Decide the chart form per question: scaling with load → line chart, log x-axis (e.g. users at once); per-user experience → table; device fit → tiers; many benchmarks → dot plot or table. Never one form for everything.
4. Decide what must be disclosed and what must not: setup and caveats yes; private infrastructure details no (describe hardware generically when required).

## Build

1. Copy `examples/<closest>/make_cards.py` as a start; keep the design tokens (README "Design system"), change layout and copy to fit the data.
2. Headline = the result as a plain fact (e.g. "An hour of Bengali audio in 1.4 seconds."). Subtitle = the comparison with bold numbers.
3. Add an explainer chip that defines every term a non-expert would trip on (e.g. "users at once", "× real time", "median wait").
4. The author's model: accent green `#0B7A5F`, thicker line, larger markers, highlighted table row. Other models: distinct colours from the palette, full Hugging Face ids, never "ours".
5. Mark anything not like-for-like with † and explain it in the footer (e.g. different server, lower bound).
6. Footer: setup, sample/run counts, caveats, and where to reproduce (dataset/repo link). Then the tag line and "Swipe →" on all but the last card.

## Render and check

1. `./fetch_fonts.sh <dir>/fonts`, then `FONTDIR=fonts python make_cards.py data.json` and `python render.py <dir>`.
2. Headless Chromium fails on some shared login hosts: render on a normal workstation or a compute job.
3. Open every PNG and check: no wrapped numbers, no overlapping labels, text >= 18 px at 1080 px, numbers match the source files exactly (including rounding), jargon defined, caveats visible, nothing private in the image text (grep the HTML too).
4. Ship lossless PNG, 1080×1350.
