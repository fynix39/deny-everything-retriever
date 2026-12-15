# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/fynix39/deny-everything-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/fynix39/deny-everything-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon drawn entirely in code: a golden retriever sits
proudly in the middle of a sofa cushion that has well and truly exploded —
white stuffing everywhere, torn lining peeled back, one spring sprung, a
cushion corner on the floor, fluff worn as a wig and hanging from his
mouth — wearing the unshakeable calm, half-lidded side-eye and smug smile
of a dog who is certain nothing happened.

## How it works

- `draw.py` draws the whole scene with PIL shapes (seeded, deterministic,
  rendered at 2x and downscaled for clean lines) and writes `entry.png`
  (1024x1024). It is committed as provenance: every pixel comes from code
  in this repository.
- `main.ts` is the entrypoint: it validates `entry.png` against the gate
  (whole PNG, 1024x1024, at most 1 MiB), writes it to `/output/entry.png`,
  and verifies the result by reading it back byte for byte.

Run it with `node main.ts` (Node 22.18+).
