# SharpByte carousel skill

A skill for Claude Code (or any coding agent) that builds SharpByte Research Instagram carousels
in the house design system: navy, Instrument Sans, Space Mono, square tiles, real charts from
real data, a photo cover and a photo close.

![Example](examples/ai-crypto-liquidity/preview/sharpbyte-ai-crypto-liquidity-01.jpg)

## Install

Clone it into your skills folder:

```
git clone https://github.com/0xSharpy/sharpbyte-carousel-skill ~/.claude/skills/sharpbyte-carousel
```

Then ask your agent for a carousel, for example: "use the sharpbyte-carousel skill to build a
carousel from this draft". With another agent, point it at `SKILL.md` and tell it to follow it.

Needs Python 3 with Pillow (`pip install pillow`) and Chrome or Edge.

## What is inside

- `SKILL.md`: the guide the agent follows (structure, design system, copy rules, chart rules,
  sourcing, checks before shipping).
- `kit/`: `carousel.py` (colours, CSS, slide chrome, photo treatment, renderer) and the brand
  assets and fonts.
- `examples/ai-crypto-liquidity/`: a finished seven-slide carousel to copy from, with its
  rendered slides in `preview/`.

Fonts are Instrument Sans and Space Mono (SIL Open Font License). The example photos are public
domain (NERSC, U.S. Department of Energy).
