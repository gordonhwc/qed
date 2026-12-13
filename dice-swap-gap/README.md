# A gap in the feasible factor swaps for two dice

[Paper (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Verification script](verify.py)

For dice with 3 and 90,662 faces, swaps 38,038 and 38,040 give valid dice
with the same sum distribution as the fair pair. Swap 38,039 would require
a negative probability on face 26,311. This disproves
[Conjecture-Problem 7.2.2(1)](https://arxiv.org/pdf/1308.6816#page=18)
in *Can you play a fair game of craps with a loaded pair of dice?* by Morrison
and Swinarski.

## Verification

Run the following command in this directory with [uv](https://docs.astral.sh/uv/).
The script uses only the Python 3.15 standard library.

```sh
uv run verify.py
```

The script uses rational bounds to check the sign of the smallest coefficient
for each swap. It also verifies that face 26,311 attains the negative minimum
for swap 38,039.

## Build

Run `tectonic proof.tex` in this directory to rebuild the PDF.

OpenAI Codex generated the proof, manuscript and verification script.
