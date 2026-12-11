# share-cards

Result cards for sharing model results on LinkedIn, X and in PDFs: lossless 1080×1350 PNGs rendered from HTML, CSS and inline SVG.
This repo holds the design philosophy, the renderer and worked examples. Each new study gets its own card layout; the principles stay.

![Serving speed, card 1](examples/bengali-stt-speed/card1.png)

## Philosophy

- **As few cards as the story needs.** Usually two: one answers the main question, one explains what it means for a user. Every card dense but calm; no filler.
- **Lead with the result as a plain-language fact.** "An hour of Bengali audio in 1.4 seconds." beats "2,598× RTF".
- **Define the jargon on the card.** A tinted chip explains terms such as *users at once* or *× real time*, so nobody has to guess.
- **Pick the chart form per question.** Scaling with load → line chart on a log axis; what each user experiences → table; fits-on-which-GPU → tiers. Not one chart for everything.
- **The author's model is visually strongest** (thicker line, larger markers, highlighted row); every other model gets its own distinct colour and its full Hugging Face id. Never "ours"; credit every team.
- **Compare only what is comparable.** Same inputs, same hardware, same settings; anything different is marked (†) and explained.
- **Honest footnotes.** Sample sizes, single runs, lower bounds, caveats, and where to reproduce it.
- **Phone first.** Body text at least 18 px at 1080 px width, tables no wider than the card, no wrapped numbers.
- **Look at every rendered card before sharing.**

## Design system

| Element | Spec |
|---|---|
| Canvas | 1080 × 1350 px, PNG (lossless) |
| Background | white → `#F6F8FB`, soft mint glow at the top right |
| Fonts | Manrope 800 for headings, kicker, table heads; Inter for body (both SIL OFL, fetched by `fetch_fonts.sh`) |
| Top bar | `huggingface.co/ehzawad` (handle in accent green) · page `01 / 02` |
| Kicker | small caps, letter-spaced, `#3B4A63` |
| Headline | 62 px Manrope 800, tight tracking, the result as a fact |
| Subtitle | 23 px, key numbers in bold |
| Explainer chip | mint tint `#EEF7F3`, border `#BFE5D7`, defines every term |
| Accent (author's model) | `#0B7A5F` |
| Other series | `#E0701B` · `#2563C9` · `#8B5CC4` · `#C0365A` · `#7D8590` |
| Footer | setup and caveats in 15 px grey, then a two-tone tag line and "Swipe →" |

## Use

```bash
pip install -r requirements.txt && playwright install chromium
./fetch_fonts.sh examples/bengali-stt-speed/fonts
cd examples/bengali-stt-speed && FONTDIR=fonts python make_cards.py data.json && python ../../render.py .
```

Run the renderer on a machine that allows headless Chromium (some shared servers' login hosts do not).

## Examples

- [`examples/bengali-stt-speed`](examples/bengali-stt-speed): serving speed of six Bengali speech-to-text models (three cards: speed, waits, accuracy).

![Serving speed, card 2](examples/bengali-stt-speed/card2.png)

## License

Code MIT (Emrul Hasan Zawad). Fonts are not included; they are downloaded under the SIL Open Font License 1.1.

## Claude Code skill

[`skills/share-cards/SKILL.md`](skills/share-cards/SKILL.md) packages the philosophy and the build/check steps as a Claude Code skill. Copy the folder into `~/.claude/skills/` (or a project's `.claude/skills/`) to use it.

## Vector output

`python render_vector.py <dir>` writes each `cardN.html` as a vector PDF (fonts embedded) and a 2x PNG; `pdftocairo -svg cardN.pdf cardN.svg` gives SVG, and `pdfunite card*.pdf cards.pdf` makes one PDF that LinkedIn shows as a swipeable document carousel.
