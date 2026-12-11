---
name: sharpbyte-carousel
description: Build a SharpByte Research Instagram carousel (1080 x 1350 slides) in the house design system, from a topic, a draft, or an older post that needs a redesign. Use when asked for a SharpByte carousel, slideshow, IG post, or "the next carousel". Covers slide structure, the visual system (navy, Instrument Sans, Space Mono, square tiles, photo cover and close), how to write the copy, how to draw the charts from real data, how to cite sources, and how to render the PNGs with the bundled kit.
---

# SharpByte carousel

A carousel is a short research note in seven or so slides. Each slide makes one point, shows the
number behind it, and says where the number came from. The look is SharpByte's own, the same one
sharpbyte.xyz and research.sharpbyte.xyz use. Do not borrow another research account's skin.

Everything you need is in this folder:

- `kit/carousel.py`: colours, CSS, header, footer, chart card, photo treatment, PNG renderer.
- `kit/assets/`: the wordmark, the shark mark, Instrument Sans and Space Mono.
- `examples/ai-crypto-liquidity/`: a finished carousel. Copy its `build.py` and change it.
  `preview/` shows what the output should look like. Look at it before you start.

## How to work

1. **Find the argument.** Write the post's claim in one sentence. If you cannot, the post is not
   ready. Then list the three to five facts that support it.
2. **Check every number.** Open the primary source for each figure (the filing, the data
   provider, the protocol's own dashboard). Write down the value, the date and the source. If a
   figure cannot be traced, drop it or say who claims it. If your pull disagrees with the draft,
   use the value you can show and tell the author.
3. **Pull the data for the charts** into `data.json` in the post's folder, with a fixed "as of"
   date. Free sources that work without a key: Binance public data (`data-api.binance.vision`),
   Yahoo Finance chart API, DefiLlama (`api.llama.fi`, `stablecoins.llama.fi`), CoinGecko.
4. **Plan the slides** using the structure below. One point per slide.
5. **Write the copy** following the copy rules. Read it out loud.
6. **Build**: copy the example folder, edit `slides()` and the chart functions in `build.py`,
   run `python build.py`.
7. **Look at every PNG at full size** before you call it done. Check the list under "Before you
   ship". Fix and re-render until it is clean.

## Slide structure

| # | Slide | What is on it |
|---|---|---|
| 1 | Cover | Navy, a real photograph, the question or claim as the title, one plain sentence under it, a row of three numbers |
| 2 | The short answer | The whole argument for someone who stops here: headline, two or three sentences, a numbered list of the parts |
| 3 to n-2 | One slide per part | Headline that states the finding, one or two sentences, one chart or a set of number tiles |
| n-1 | What to watch | The things that would change the view, each with a concrete level or date |
| n | Close | Navy-tinted photo, the conclusion as the title, two short paragraphs, the wordmark, the full source list |

Five to eight slides. Vary the rhythm: one inner slide can open with a navy band (see slide 4
in the example) so the middle is not five white pages in a row.

## The visual system

All of this is already in `kit/carousel.py`. Use the classes; do not restyle per post.

**Colour**

| Token | Hex | Use |
|---|---|---|
| NAVY | `#0c4b78` | Cover, close, bands, chart header bars, the main series |
| NAVY9 | `#0a2a45` | Deep navy for overlays and the stat row |
| PAPER | `#f6f6f6` | Inner slide background |
| INK | `#090f15` | Headlines and body on paper |
| B6 | `#0b75be` | The blue phrase in a headline on paper |
| B3 | `#7fc6f4` | The blue phrase in a headline on navy, labels on navy |
| B2 | `#bde1fa` | Secondary chart fill, body text on navy |
| AMBER | `#e8a020` | The second series only (the thing being compared against) |
| EDGE | `#dfe3e7` | Hairlines, tile borders, gridlines |

Two series colours at most: navy and amber. No red, no green, no gradients on charts.

**Type**

- Headlines: Instrument Sans 600, tight tracking, sentence case. One phrase in blue using `<em>`.
- Body: Instrument Sans 400, about 27 to 30 px. Bold only for the one or two numbers that matter.
- Labels, figures, page numbers, sources: Space Mono, uppercase, letter-spaced.
- Big numbers in tiles: Space Mono 700. Write a real minus sign (use `mn()`).

**Shapes**

- Square corners everywhere. Tiles are white with a 1.5 px hairline border.
- Charts sit in a `card()`: white box, navy title bar with the chart title on the left and the
  unit on the right.
- Header on every slide: wordmark, "RESEARCH", page number, hairline. Footer: source line.
  The cover and the close carry no page number (`header(i, dark=True, pg=False)`) and no label
  line above the title. Keep those two as clean as possible.
- No section label above the headline, no "swipe" prompt, no emoji, no icons, no drop shadows.

**Pictures**

- The cover and the close each use one real photograph, run through `duotone()` so it sits in
  the navy ramp. The cover photo fills the lower two thirds; the close is the photo under a navy
  tint.
- Use photos you are allowed to use: public domain or CC0 (Wikimedia Commons, US government
  agencies, Unsplash). Credit them in the fine print on the last slide.
- Pick a photo of the actual subject (a data centre for an AI post, a trading floor for a
  markets post). No AI-generated images, no stock illustrations, no 3D coins.
- Never put a person's name or face on a slide as the author.

## Copy rules

Write the way a person on the desk would explain it to a colleague.

- **The headline states the finding.** "AI startups now get most of the world's venture money",
  not "The venture landscape". If the headline could sit on any post, rewrite it.
- **Say it once, plainly.** No slogans, no dramatic one-liners, no "not X, but Y" unless you are
  correcting something the reader really believes (the cover question counts).
- **Numbers carry the emphasis.** Give the figure, the period and the source: "AI startups took
  80% of global venture funding in Q1 2026, according to Crunchbase."
- **Short sentences, common words.** "fell", "rose", "sold", not "bled liquidity" or "captured
  upside". No "landscape", "narrative shift", "paradigm", "unlock".
- **No dashes as punctuation.** Use a comma, a full stop, or "to" for ranges ("85 to 91%").
- **House number style:** `$115.8B`, `$62,000`, `32K BTC`, `Q1 2026`, `25 Nov 2026`, `−27%`.
- **Use the protocol's or company's own terms** for its products. Check them against its docs.
- **Length:** headline up to about 12 words, body two or three sentences per slide, tile
  captions one line or two.
- If the draft is in Indonesian or mixed, keep the language the author chose; the same rules
  apply.

## Chart rules

- Draw charts as SVG in `build.py` from `data.json`. Never screenshot someone else's chart.
- One idea per chart. Title in the card bar says what is plotted; the unit goes on the right.
- Label the ends of lines directly with the value instead of relying on a legend alone.
- At most four numbered notes on a chart; place them in empty space and check none overlaps a
  line or another note.
- Start bar axes at zero. For indexed lines say the base ("30 Oct = 100").
- Stop every series on the same "as of" date and print that date.
- If a number in the text also appears in a chart, both must come from the same pull.

## Sources

- Every slide with a number has a source line in the footer: `SOURCE: CRUNCHBASE, CRYPTORANK`.
- The last slide lists every source, the "as of" date, the photo credit, and
  `FOR INFORMATION ONLY. NOT FINANCIAL ADVICE.`
- Keep a `README.md` in the post's folder: where each number came from, what you could not
  verify, and anything that differs from the author's draft.

## Building

Needs Python 3 with Pillow (`pip install pillow`) and Chrome or Edge installed. Set the
`CAROUSEL_BROWSER` environment variable to the browser's path if it is not found.

```
cp -r examples/ai-crypto-liquidity posts/2027-01-15-my-topic
cd posts/2027-01-15-my-topic
python build.py            # writes out/s1.html ... and out/png/*.png at 2160 x 2700
python build.py --no-png   # HTML only, open out/slides.html in a browser to check layout
```

In `build.py`:

```python
from carousel import *          # tokens, header, footer, card, key, duotone, render ...
setup(HERE, total=7, name="sharpbyte-my-topic")
duotone("my-photo.jpg", "cover.jpg", "#04182b", "#eef8ff", 0.72)   # photos/ -> out/img/
render(slides(data))
```

Each slide is an HTML string: `<section class="slide">` for paper, `<section class="slide navy
cover">` and `<section class="slide navy close">` for the two photo slides. Read the example's
`slides()` for the markup of each layout: `.rows` (numbered list), `.tiles two` / `.tiles three`
(number tiles), `.pair` (two figures side by side), `.call` (one navy callout line, at most one
per carousel), `.band` (navy top block), `.statrow` (cover numbers).

## Before you ship

Open each PNG at full size and check:

- Nothing overlaps or is cut off; the footer source line is fully visible.
- No slide is left with a large empty area at the bottom. Grow the chart or the tiles to fill it.
- Every number matches `data.json` or the cited source, with the right sign and unit.
- Headlines read as findings. Read the copy aloud once more for anything stiff.
- The cover works as a thumbnail: title readable at phone size, photo recognisable.
- No en or em dashes, no section labels, no "swipe".
- Dates that have already passed by posting day are updated or removed.

Do not post anything yourself. Hand the PNGs and the caption back to the person who asked.
